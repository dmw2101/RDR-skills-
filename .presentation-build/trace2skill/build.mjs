import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const workspaceDir = "C:/Users/user/Desktop/Ashwin-SOP/RDR-skills";
const skillDir = "C:/Users/user/.codex/plugins/cache/openai-primary-runtime/presentations/26.1015.12040/skills/presentations";
const buildDir = path.join(workspaceDir, ".presentation-build/trace2skill");
const outputDir = path.join(workspaceDir, "presentations");
const finalPath = path.join(outputDir, "Trace2Skill-Integration-Plan.pptx");
const draftPath = path.join(buildDir, "draft.pptx");
const canvas = { width: 1280, height: 720 };

const C = {
  ink: "#17393C",
  body: "#34595D",
  muted: "#5C7474",
  teal: "#138779",
  tealDark: "#146A66",
  tealPale: "#E5F2EF",
  blue: "#487A8D",
  bluePale: "#E9F1F5",
  amber: "#B9802A",
  amberPale: "#F8F0E2",
  white: "#FFFFFF",
  bg: "#F7F9F7",
  border: "#CAD8D4",
  line: "#7D9290",
  green: "#2F8C68",
  red: "#B95F58",
};

const presentation = Presentation.create({ slideSize: canvas });
presentation.theme.colorScheme = {
  name: "Trace2Skill RDR",
  themeColors: {
    accent1: C.teal, accent2: C.blue, accent3: C.amber, accent4: C.red,
    accent5: "#886BAA", accent6: C.green,
    bg1: C.white, bg2: C.bg, tx1: C.ink, tx2: C.body,
    dk1: "#000000", dk2: C.ink, lt1: C.white, lt2: C.tealPale,
    hlink: C.blue, folHlink: "#886BAA",
  },
};

function addText(slide, name, value, x, y, w, h, options = {}) {
  const shape = slide.shapes.add({
    geometry: "textbox",
    name,
    position: { left: x, top: y, width: w, height: h },
    fill: "none",
    line: { style: "solid", fill: "none", width: 0 },
  });
  shape.text = value;
  shape.text.style = {
    typeface: "Arial",
    fontSize: options.size ?? 23,
    bold: options.bold ?? false,
    color: options.color ?? C.body,
    alignment: options.align ?? "left",
    verticalAlignment: options.valign ?? "middle",
    lineSpacing: options.spacing ?? 1.04,
    insets: options.insets ?? 0,
    wrap: "square",
    autoFit: "none",
  };
  return shape;
}

function addBox(slide, name, x, y, w, h, options = {}) {
  return slide.shapes.add({
    geometry: options.geometry ?? "roundRect",
    name,
    position: { left: x, top: y, width: w, height: h },
    fill: options.fill ?? C.white,
    line: { style: "solid", fill: options.stroke ?? C.border, width: options.width ?? 1.5 },
    borderRadius: options.radius ?? 12,
  });
}

function addConnector(slide, from, to, options = {}) {
  return slide.shapes.connect(from, to, {
    kind: options.kind ?? "straight",
    fromSide: options.fromSide ?? "right",
    toSide: options.toSide ?? "left",
    line: { style: "solid", fill: options.color ?? C.line, width: options.width ?? 2 },
    tail: { type: "triangle", width: "sm", length: "sm" },
  });
}

function addRule(slide, x1, y1, x2, y2, color = C.border, width = 1.3) {
  return slide.shapes.add({
    geometry: "line",
    position: { left: x1, top: y1, width: x2 - x1, height: y2 - y1 },
    fill: "none",
    line: { style: "solid", fill: color, width },
  });
}

function header(slide, title, subtitle, page) {
  slide.background.fill = C.bg;
  addText(slide, `title-${page}`, title, 72, 48, 1128, 62,
    { size: 50, bold: true, color: C.ink });
  addText(slide, `subtitle-${page}`, subtitle, 76, 116, 1120, 42,
    { size: 23, color: C.body });
  addRule(slide, 76, 675, 1204, 675, C.border, 1);
  addText(slide, `page-${page}`, `0${page} / 04`, 1116, 683, 84, 22,
    { size: 15, color: C.muted, align: "right" });
}

function processNode(slide, x, name, kicker, title, body, accent) {
  const box = addBox(slide, name, x, 216, 246, 266, { stroke: C.border, width: 1.2, radius: 10 });
  slide.shapes.add({
    geometry: "rect", name: `${name}-accent`,
    position: { left: x, top: 216, width: 8, height: 266 },
    fill: accent, line: { style: "solid", fill: accent, width: 0 },
  });
  addText(slide, `${name}-kicker`, kicker.toUpperCase(), x + 23, 238, 204, 26,
    { size: 16, bold: true, color: accent });
  addText(slide, `${name}-title`, title, x + 22, 278, 205, 62,
    { size: 26, bold: true, color: C.ink });
  addText(slide, `${name}-body`, body, x + 22, 352, 204, 112,
    { size: 22, color: C.body, spacing: 1.08 });
  return box;
}

// Slide 1: whole integration boundary.
{
  const slide = presentation.slides.add();
  header(slide, "Trace2Skill integration", "Verified failures become scoped skill exceptions, selected from task context.", 1);
  const nodes = [
    processNode(slide, 78, "trace", "Existing pipeline", "Trace2Skill", "Run with base skill\nVerify result\nAnalyze failures", C.blue),
    processNode(slide, 360, "map", "New handoff", "Structured patch", "Procedure scope\nWhen condition\nInstruction edits", C.teal),
    processNode(slide, 642, "state", "Reference insertion", "Skill tree", "Condition registry\nParent-child rules\nInstruction blocks", C.amber),
    processNode(slide, 924, "runtime", "Task-time use", "RDR runtime", "Evaluate context\nFollow true paths\nCompose inherited fragments", C.tealDark),
  ];
  addConnector(slide, nodes[0], nodes[1]);
  addConnector(slide, nodes[1], nodes[2]);
  addConnector(slide, nodes[2], nodes[3]);
  addText(slide, "slide1-status-label", "CURRENT STATUS", 80, 526, 180, 26,
    { size: 17, bold: true, color: C.tealDark });
  addText(slide, "slide1-status", "Offline demo covers structured proposal, scoped insertion, replay, and skill rendering.",
    80, 555, 1120, 35, { size: 23, color: C.ink });
  addText(slide, "slide1-caveat", "Model quality is untested. Production traversal needs the MCRDR inheritance fix.",
    80, 602, 1120, 32, { size: 22, color: C.muted });
  slide.speakerNotes.text = "The existing Trace2Skill execution, verification and analysis stages stay intact. The bridge replaces only the map output boundary in the offline prototype. The reference engine implements the intended inherited-fragment behavior while the production MCRDR adapter remains blocked by upstream terminal-conclusion suppression.";
}

// Slide 2: model handoff and deterministic insertion.
{
  const slide = presentation.slides.add();
  header(slide, "Failure to a conditional node", "The patch creator proposes the correction; code selects its place in the tree.", 2);

  addText(slide, "creator-heading", "PATCH CREATOR", 74, 192, 500, 38,
    { size: 27, bold: true, color: C.tealDark });
  addText(slide, "creator-input-label", "Receives", 76, 244, 130, 28,
    { size: 19, bold: true, color: C.muted });
  addText(slide, "creator-input", "Condition registry\nFailed task context and frozen skill\nVerified analysis and source evidence",
    76, 276, 520, 112, { size: 23, color: C.ink, spacing: 1.12 });
  addText(slide, "creator-output-label", "Returns in one response", 76, 405, 400, 30,
    { size: 19, bold: true, color: C.muted });
  addText(slide, "creator-output", "Scope: the existing procedure\nWhen: the distinguishing case\nJudgments: all conditions on this case\nEdit: add, replace, or remove a whole block",
    76, 440, 520, 154, { size: 23, color: C.ink, spacing: 1.08 });
  addText(slide, "creator-boundary", "No tree or node IDs enter the prompt.", 76, 612, 520, 34,
    { size: 20, bold: true, color: C.tealDark });

  addRule(slide, 638, 198, 638, 634, C.border, 1.5);
  addText(slide, "placement-heading", "INSERTION CODE", 688, 192, 510, 38,
    { size: 27, bold: true, color: C.amber });

  const insertSteps = [
    ["01", "Check evidence", "Require failed comparison and verified repair analysis."],
    ["02", "Choose the scope anchor", "Pick the deepest existing path implied by the procedure."],
    ["03", "Add the child rule", "Reuse or register a condition. Guard by scope AND case."],
    ["04", "Replay before saving", "Protected cases must be known exclusions with unchanged guidance."],
  ];
  let y = 246;
  for (const [number, title, detail] of insertSteps) {
    addText(slide, `insert-${number}-number`, number, 690, y, 44, 32,
      { size: 18, bold: true, color: C.amber });
    addText(slide, `insert-${number}-title`, title, 742, y - 2, 440, 32,
      { size: 22, bold: true, color: C.ink });
    addText(slide, `insert-${number}-detail`, detail, 742, y + 32, 450, 54,
      { size: 22, color: C.body });
    y += 96;
  }
  addText(slide, "placement-footer", "Ambiguous scope, partial edits, or conflicts go to review.",
    688, 632, 510, 30, { size: 20, color: C.muted });
  slide.speakerNotes.text = "For example, the creator can propose that workbook aggregation is the scope and formula presence is the exception condition. Code traverses the existing tree using the source judgments, chooses a unique scope-compatible ancestor, registers any new rule, and adds a child guarded by both expressions. The creator never needs the topology. A verified analyst repair establishes the failure diagnosis, not the skill patch's effectiveness.";
}

// Slide 3: explicit task-time traversal and fragment inheritance.
{
  const slide = presentation.slides.add();
  header(slide, "Task-time traversal", "One context evaluation feeds deterministic rule matching and fragment composition.", 3);

  const tree = [
    { id: "root", x: 72, y: 195, w: 430, h: 65, fill: C.ink, label: "0   GENERAL GUIDANCE", detail: "Base skill fragments" , light: true },
    { id: "scope", x: 132, y: 291, w: 500, h: 70, fill: C.tealPale, label: "1   WORKBOOK AGGREGATION", detail: "Procedure scope" },
    { id: "formula", x: 192, y: 394, w: 520, h: 84, fill: C.amberPale, label: "2   INPUT CONTAINS FORMULAS", detail: "Add formula-preserving writeback" },
    { id: "values", x: 252, y: 511, w: 520, h: 88, fill: C.bluePale, label: "3   FINAL VALUES REQUESTED", detail: "Remove that formula block; add values-only output" },
  ];
  const boxes = [];
  for (const item of tree) {
    const shape = addBox(slide, `tree-${item.id}`, item.x, item.y, item.w, item.h,
      { fill: item.fill, stroke: item.id === "root" ? C.ink : C.border, width: item.id === "root" ? 1 : 1.3, radius: 9 });
    boxes.push(shape);
    addText(slide, `tree-${item.id}-label`, item.label, item.x + 17, item.y + 8, item.w - 32, 26,
      { size: 17, bold: true, color: item.light ? C.white : (item.id === "formula" ? C.amber : C.tealDark) });
    addText(slide, `tree-${item.id}-detail`, item.detail, item.x + 17, item.y + 34, item.w - 32, item.h - 40,
      { size: 22, color: item.light ? C.white : C.ink });
  }
  for (let i = 0; i < boxes.length - 1; i++) {
    addConnector(slide, boxes[i], boxes[i + 1], { kind: "elbow", fromSide: "bottom", toSide: "top", color: C.line, width: 1.8 });
  }

  addRule(slide, 816, 198, 816, 624, C.border, 1.5);
  addText(slide, "traversal-eval-title", "Evaluate once", 852, 202, 360, 35,
    { size: 25, bold: true, color: C.tealDark });
  addText(slide, "traversal-eval-body", "Judge each registry condition true, false, or unknown once per context.",
    852, 243, 350, 90, { size: 23, color: C.body, spacing: 1.08 });
  addText(slide, "traversal-branch-title", "Follow only true paths", 852, 351, 360, 35,
    { size: 25, bold: true, color: C.tealDark });
  addText(slide, "traversal-branch-body", "Only true activates a node. False or unknown blocks its descendants. New observations trigger reevaluation.",
    852, 392, 350, 100, { size: 23, color: C.body, spacing: 1.08 });
  addText(slide, "traversal-compose-title", "Keep inherited guidance", 852, 510, 360, 35,
    { size: 25, bold: true, color: C.tealDark });
  addText(slide, "traversal-compose-body", "Children change named blocks only. Unchanged parent guidance stays.",
    852, 551, 350, 80, { size: 23, color: C.body, spacing: 1.08 });
  addText(slide, "traversal-reference-note", "Illustrates the reference semantics. Production inheritance still needs the upstream engine fix.",
    74, 626, 1120, 31, { size: 17, color: C.muted });
  slide.speakerNotes.text = "Read this as a path through the tree for one task. If the workbook is an aggregation task, the scope node matches. If inspection confirms formulas, the formula node adds its writeback guidance. If the task also requests final values, the deeper node removes only that formula-output block and supplies a values-only instruction. The general skill and aggregation guidance remain. Unknown doesn't activate a rule and cannot prove that a protected example is safely excluded. This describes the reference composer; the current upstream engine reports only the terminal conclusion.";
}

// Slide 4: implemented evidence, live model work, and the separate engine blocker.
{
  const slide = presentation.slides.add();
  header(slide, "Verification status and next run", "No GPU used offline. Semantic quality needs live inference on a GPU or hosted model.", 4);

  addText(slide, "offline-heading", "VERIFIED OFFLINE", 76, 194, 505, 38,
    { size: 27, bold: true, color: C.tealDark });
  addText(slide, "offline-metrics", "37 acceptance scenarios\n72 existing tests passed", 76, 238, 530, 64,
    { size: 24, bold: true, color: C.ink, spacing: 1.06 });
  addText(slide, "offline-detail", "Zero model calls and no network access.\n\nXLSX skill files and resources round-trip unchanged.\n\nRendered skill passes the format validator.\n\nRecorded demo inserts nested exceptions and replays protected contexts.",
    76, 316, 520, 250, { size: 23, color: C.body, spacing: 1.08 });

  addRule(slide, 640, 196, 640, 560, C.border, 1.5);
  addText(slide, "gpu-heading", "WITH LIVE MODEL ACCESS", 692, 194, 510, 38,
    { size: 27, bold: true, color: C.amber });
  addText(slide, "gpu-details", "Condition evaluation\nTest true / false / unknown accuracy, evidence, and larger registries.\n\nStructured patch creation\nCheck rule reuse, scope, safe edits, and source-case judgments.\n\nTask outcomes\nStart with three evolution tasks and one worker. Replay repairs and protected successes, then compare accuracy and regressions.",
    692, 244, 510, 324, { size: 23, color: C.body, spacing: 1.02 });

  addBox(slide, "engine-blocker", 76, 578, 1128, 84,
    { fill: C.amberPale, stroke: "#E5CFA8", width: 1.1, radius: 8 });
  addText(slide, "engine-blocker-title", "SEPARATE CODE FIX, NO GPU", 94, 586, 320, 24,
    { size: 16, bold: true, color: C.amber });
  addText(slide, "engine-blocker-body", "No GPU needed: upstream fires nodes 0, 1, 2 but reports only node 2. Restore inherited conclusions and adapt tree loading plus fragment add/remove before production.",
    94, 610, 1088, 50, { size: 21, color: C.ink });
  slide.speakerNotes.text = "The counts and XLSX checks come from the local offline verification report. The model quality questions remain open because all MAP and evaluation outputs in the demo are hand-authored recordings. The current engine probe fires all three nodes but only reports the terminal node, so the intended parent-plus-child fragment composition is not yet available through the production engine. That requires code and can be tested without a GPU.";
}

if (await fs.stat(finalPath).then(() => true).catch(() => false)) {
  throw new Error(`Refusing to overwrite existing output: ${finalPath}`);
}
await fs.mkdir(buildDir, { recursive: true });
await fs.mkdir(outputDir, { recursive: true });

// Read back the authored deck before exporting; retain this private evidence.
const snapshot = await presentation.inspect({ kind: "slide,textbox,shape,notes", limit: 2000 });
if (!snapshot?.ndjson) throw new Error("Presentation inspection did not return structural readback");
await fs.writeFile(path.join(buildDir, "raw-output.ndjson"), snapshot.ndjson, "utf8");
if (presentation.slides.items.length !== 4) throw new Error("Expected exactly four slides");
for (const required of ["Trace2Skill integration", "Failure to a conditional node", "Task-time traversal", "Verification status and next run"]) {
  if (!snapshot.ndjson.includes(required)) throw new Error(`Missing slide title: ${required}`);
}
for (const slide of presentation.slides.items) {
  if (!slide.speakerNotes.text?.trim()) throw new Error("A slide is missing presenter notes");
}

const draft = await PresentationFile.exportPptx(presentation);
await draft.save(draftPath);

const { finalizePresentation } = await import(pathToFileURL(
  path.join(skillDir, "container_tools/artifact_tool_utils.mjs"),
).href);
const receiptPath = path.join(buildDir, "validation-final.json");
const result = await finalizePresentation({
  explicitTotalSlideCount: 4,
  requiredNativeTableOwnerSlides: [],
  requiredNativeChartOwnerSlides: [],
  workspaceDir,
  candidatePath: draftPath,
  finalPath,
  pythonExecutable: "C:/Users/user/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe",
  integrityValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_package_integrity.py"),
  layoutValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_layout_geometry.py"),
  layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry", "--validate-heading-fit"],
  fontPolicy: { basis: "design", families: ["Arial"] },
  verifyArtifactToolImport: true,
  receiptPath,
});
await fs.writeFile(path.join(buildDir, "finalizer-result.json"), JSON.stringify(result, null, 2), "utf8");

// Render the actual finalized PPTX for visual review and keep its slide previews private.
const imported = await PresentationFile.importPptx(await (await import("@oai/artifact-tool")).FileBlob.load(finalPath));
if (imported.slides.items.length !== 4) throw new Error("Finalized PPTX did not reopen with four slides");
const renderDir = path.join(buildDir, "rendered-final");
await fs.mkdir(renderDir, { recursive: true });
const previews = await imported.render({ scale: 1 });
for (let index = 0; index < previews.length; index++) {
  await fs.writeFile(path.join(renderDir, `slide-${String(index + 1).padStart(2, "0")}.png`),
    new Uint8Array(await previews[index].arrayBuffer()));
}
const montage = await imported.render({ montage: { columns: 2, slideWidth: 640, gap: 16, padding: 16, background: C.bg } });
await fs.writeFile(path.join(renderDir, "montage.png"), new Uint8Array(await montage.arrayBuffer()));

console.log(JSON.stringify({ finalPath, slideCount: imported.slides.items.length, receiptPath, renderDir, result }, null, 2));
