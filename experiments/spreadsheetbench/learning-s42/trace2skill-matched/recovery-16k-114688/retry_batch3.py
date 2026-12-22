import fcntl
import json
from pathlib import Path

from openai import OpenAI

import resume as recovery

CAP = 64000
TIMEOUT = 4500


class RetryBatchThree(recovery.Recovery):
    def _run_single_merge(self, skill_state, patches, level, merge_idx):
        if (level, merge_idx) != (2, 3):
            return super()._run_single_merge(skill_state, patches, level, merge_idx)

        settings = self.client.generation_config.copy()
        settings.update(max_tokens=CAP, temperature=self.temperature, timeout=TIMEOUT)
        assert settings['extra_body']['chat_template_kwargs']['enable_thinking'] is True
        client = OpenAI(base_url=self.client.base_url, api_key=self.client.api_key,
                        timeout=TIMEOUT, max_retries=0)
        system = self._merge_system_prompt
        prompt = self._build_merge_user_message(skill_state, patches)
        recovery.record('64k-request-start', level=level, batch=merge_idx,
                        max_output_tokens=CAP, timeout_seconds=TIMEOUT, thinking=True)
        response = client.chat.completions.create(
            model=self.client.model,
            messages=[{'role': 'system', 'content': system}, {'role': 'user', 'content': prompt}],
            **settings,
        )
        choice = response.choices[0]
        text, _ = self.client._parse_response(response)
        recovery.record('64k-model-response', finish=choice.finish_reason,
                        usage=response.usage.model_dump() if response.usage else None,
                        visible_chars=len(text))
        label = f'batch_{merge_idx:04d}'
        phase = f'merge_level_{level}'
        self._save_prompt_response(phase, label, system, prompt, text)
        parsed = self._parse_patches(
            text, tag='merged_patch', phase=phase, label=label,
            conversation_trace=[('system', system), ('user', prompt), ('assistant', text)],
        )
        if not parsed or not any(p.edits for p in parsed):
            raise RuntimeError('The single 64k attempt produced no usable patch; see events.jsonl')
        recovery.record('64k-merge-passed', level=level, batch=merge_idx, outputs=len(parsed))
        return parsed


if __name__ == '__main__':
    lock = (recovery.OUT / 'resume.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    recovery.Recovery = RetryBatchThree
    try:
        recovery.main()
    except BaseException as error:
        recovery.record('stopped', error=str(error))
        raise
