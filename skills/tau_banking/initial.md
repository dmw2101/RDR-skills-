# Tau-Banking knowledge corpus

Browsing view of the original documents; see README.md.


---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_001.json; id: doc_bank_accounts_bank_accounts_(general)_001 -->
## Internal: Opening Personal Checking Accounts

## Eligibility Requirements

To open a personal checking account, ensure all of the following are true:
1. The customer is verified.
2. The customer is at least 18 years old.
3. The customer does not exceed 4 personal checking accounts.
4. The customer has no checking accounts closed for cause in the past 6 months.

## Opening Procedure

1. Verify customer identity.
2. Check eligibility requirements listed above.
3. Confirm the customer's desired account_class selection.
   - Personal checking account_class options must use the full official name ending with 'Account' (e.g., 'Blue Account', 'Green Account (checking)').
4. Use open_bank_account_4821 to open the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_002.json; id: doc_bank_accounts_bank_accounts_(general)_002 -->
## Internal: Opening Personal Savings Accounts

## Scope and Focus

Procedure for opening personal savings accounts. Eligibility requirements: 1) Customer must be verified, 2) Customer must already have at least one active Rho-Bank checking account, 3) Cannot have more than 5 personal savings accounts, 4) Must not have any accounts in collections or with negative balances, 5) Must have held their checking account for at least 14 days. Steps: 1) Verify customer identity, 2) Check eligibility requirements, 3) Confirm account selection with customer, 4) Use open_bank_account_4821 to open the account (note: account_class must use the full official name ending with 'Account', e.g., 'Silver Plus Account', 'Gold Account'), 5) Ask the customer if they would like you to transfer the opening deposit from their checking account now. If yes, use transfer_funds_between_bank_accounts_7291 to transfer the required amount. If no, inform them they have 30 days to fund the account (via internal transfer or external deposit) or the account will be closed.

## Eligibility Requirements (Internal Checklist)

Confirm all of the following before proceeding:
- Customer identity is verified in our systems.
- Customer has at least one active Rho-Bank checking account.
- Customer currently holds fewer than 5 personal savings accounts.
- Customer has no accounts in collections and no negative balances.
- The customer’s checking account tenure is at least 14 days.

Do not proceed if any item above is not met.

## Step-by-Step Procedure

1) Verify identity
- Authenticate the customer and confirm identity verification status on file.

2) Check eligibility
- Confirm an active checking account exists and meets the 14-day tenure requirement.
- Count existing personal savings accounts; ensure the customer is below the 5 limit.
- Review account status; there must be no collections activity and no negative balances.

3) Confirm account selection
- Discuss available personal savings account options with the customer.
- Capture the exact account_class string. It must be the full official name ending with “Account” (for example, “Silver Plus Account”, “Gold Account”).

4) Open the savings account (agent action)
- Use the open_bank_account_4821 tool with account_type set to 'savings' and the confirmed account_class.

5) Arrange opening deposit
- Ask the customer if they want you to transfer the opening deposit from their checking account now.
  - If yes: use transfer_funds_between_bank_accounts_7291 to transfer the required amount from the customer’s checking account to the newly opened savings account.
  - If no: inform the customer they have 30 days to fund the account (via internal transfer or external deposit) or the account will be closed.

6) Confirm completion
- Provide the new account details and confirm the funding status or the funding deadline.

## Agent Tool Usage (Internal Only)

The AGENT calls these tools directly to perform actions on behalf of the customer. Do not ask the customer to call tools or provide tool parameters.

- Tool: open_bank_account_4821(user_id, account_type, account_class)
  - When to call: After steps 1–3, once eligibility is confirmed and the customer has selected an account_class.
  - How to set parameters:
    - user_id: the authenticated customer’s user identifier.
    - account_type: 'savings' for personal savings accounts.
    - account_class: the full official account name ending with 'Account' exactly as confirmed with the customer.
  - Expected outcome: Creates a new personal savings account for the customer.

- Tool: transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)
  - When to call: In step 5, only if the customer authorizes an immediate transfer for the opening deposit.
  - How to set parameters:
    - source_account_id: the customer's Rho-Bank checking account to be debited.
    - destination_account_id: the newly opened personal savings account to be credited.
    - amount: the required opening deposit amount confirmed with the customer.
  - Expected outcome: Moves funds from checking to savings to complete the opening deposit.

## Decision Points and Handling

- Exceeds savings account limit: If the customer already has 5 personal savings accounts, do not open a new one. Inform the customer they have reached the maximum.
- Insufficient checking tenure: If the checking account has been open fewer than 14 days, advise the customer when they will become eligible.
- Collections or negative balances: Resolve these issues first; do not proceed until all accounts are in good standing.
- Customer defers funding: Clearly communicate the 30-day funding window and the consequence of closure if unfunded. Document the acknowledgment in the interaction notes.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_003.json; id: doc_bank_accounts_bank_accounts_(general)_003 -->
## Internal: Opening Business Checking Accounts

## Eligibility Requirements

To open a business checking account, ensure all of the following are true:
1. The customer is verified.
2. The customer has at least one existing personal checking account with status OPEN.
3. The customer does not exceed 6 business checking accounts.
4. The customer has no accounts with status CLOSED.
5. The customer's existing checking account has a balance of at least $500.

## Opening Procedure

1. Verify customer identity.
2. Check eligibility requirements listed above.
3. Confirm the customer's desired account_class selection.
   - Business checking account_class options include Navy Blue, Cobalt Blue, True Blue, etc.
4. Use open_bank_account_4821 to open the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_004.json; id: doc_bank_accounts_bank_accounts_(general)_004 -->
## Internal: Opening Business Savings Accounts

## Description

Procedure for opening business savings accounts. Eligibility requirements: 1) Customer must be verified, 2) Customer must already have at least one business checking account with status OPEN, 3) Customer cannot have more than 4 business savings accounts, 4) Customer must not have any accounts with negative balances, 5) Existing business checking account must have been open for at least 30 days, 6) Existing business checking account must have a balance of at least $2,500. Steps: 1) Verify customer identity, 2) Check eligibility requirements, 3) Confirm account selection with customer (business savings account_class options include Bronze Saver Account, Silver Saver Account, etc.), 4) Use open_bank_account_4821 to open the account, 5) Ask the customer if they would like you to transfer the opening deposit from their business checking account now. If yes, use transfer_funds_between_bank_accounts_7291 to transfer the required amount. If no, inform them they have 30 days to fund the account (via internal transfer or external deposit) or the account will be closed.

## Eligibility Requirements

Confirm all of the following before proceeding:
- Customer identity is verified.
- Customer has at least one business checking account with status OPEN.
- Customer has fewer than 4 existing business savings accounts.
- Customer has no accounts with negative balances.
- At least one existing business checking account has been open for at least 30 days.
- That business checking account has a current balance of at least $2,500.

Notes:
- Use the qualifying OPEN business checking account that meets both the tenure and balance thresholds as the source for the optional opening deposit transfer.

## Step-by-Step Procedure

1) Verify customer identity.
2) Check eligibility requirements (see list above).
3) Confirm account selection with the customer:
   - Ask for the desired business savings account_class (e.g., Bronze Saver Account, Silver Saver Account, etc.).
   - Ensure you capture the exact official account_class name ending with “Account.”
4) Open the new business savings account using the agent tool (see Tool Instructions below).
5) Funding the opening deposit:
   - Ask the customer if they want you to transfer the opening deposit now from their eligible business checking account.
   - If yes: initiate the internal transfer using the agent tool (see Tool Instructions below).
   - If no: inform the customer they have 30 days to fund the account via internal transfer or external deposit; otherwise, the account will be closed.

## Agent Tool Instructions

The AGENT calls these tools directly to perform actions on behalf of the customer. Do not expose tool details to the customer.

### Tool: open_bank_account_4821

- Signature:
  - open_bank_account_4821(user_id, account_type, account_class)
- When to call:
  - After eligibility is confirmed and the customer has selected the desired business savings account_class.
- How to call:
  - Set account_type to 'savings'.
  - Set account_class to the exact official name provided by the customer (e.g., 'Bronze Saver Account').
- Expected outcome:
  - Returns a new savings account record (capture the new account_id for subsequent actions).

### Tool: transfer_funds_between_bank_accounts_7291

- Signature:
  - transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)
- When to call:
  - Only if the customer authorizes transferring the opening deposit now.
- How to call:
  - source_account_id: the qualifying OPEN business checking account that meets the 30-day tenure and $2,500 balance requirements.
  - destination_account_id: the newly opened business savings account_id.
  - amount: the required opening deposit amount confirmed with the customer.
- If the transfer fails (e.g., insufficient funds):
  - Inform the customer and remind them they have 30 days to fund the account via internal transfer or external deposit, or the account will be closed.

## Checklist Before Opening

- Customer identity verified.
- OPEN business checking account identified and qualified (≥ 30 days open and ≥ $2,500 balance).
- Savings account count confirmed is < 4.
- No negative balances across any accounts.
- Customer-confirmed account_class captured exactly.

## Post-Opening Actions

- If the customer funds now: complete the transfer and confirm success.
- If the customer defers funding: clearly communicate the 30-day deadline and acceptable methods (internal transfer or external deposit), and note that the account will be closed if not funded within that timeframe.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_005.json; id: doc_bank_accounts_bank_accounts_(general)_005 -->
## Internal: Closing Personal Checking Accounts

## Pre-Closure Requirements

Verify all of the following before closing:
- If an early closure fee applies, the account balance must be at least the fee amount; otherwise, account balance (current_holdings) must be $0. The fee is deducted directly from the account balance and there is no alternative payment method.
- Account status is OPEN
- No pending transactions for this account

## Tier-Specific Closure Requirements

- ENTRY TIER (Light Blue Account, Light Green Account, Green Fee-Free Account)
  - Early closure fee: $15 if closed within 30 days
  - Notice period: 0 days

- MID TIER (Blue Account, Green Account (checking))
  - Early closure fee: $25 if closed within 60 days
  - Notice period: 3 days

- PREMIUM TIER (Evergreen Account)
  - Early closure fee: $50 if closed within 90 days
  - Notice period: 7 days

- ELITE TIER (Bluest Account)
  - Early closure fee: $100 if closed within 180 days
  - Notice period: 14 days

## Closure Procedure

1. Verify pre-closure requirements are met.
2. Determine the account tier and applicable fees/notice period.
3. Use close_bank_account_7392 to close the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_006.json; id: doc_bank_accounts_bank_accounts_(general)_006 -->
## Internal: Closing Personal Savings Accounts

## Pre-Closure Requirements

Verify all of the following before closing:
- If an early closure fee applies, the account balance must be at least the fee amount; otherwise, account balance (current_holdings) must be $0. The fee is deducted directly from the account balance and there is no alternative payment method.
- Account status is OPEN
- No pending transactions for this account

## Tier-Specific Closure Requirements

- ENTRY TIER (Bronze Account)
  - Early closure fee: $20 if closed within 60 days
  - Notice period: 1 days

- MID TIER (Silver Account, Silver Plus Account)
  - Early closure fee: $35 if closed within 90 days
  - Notice period: 5 days

- PREMIUM TIER (Gold Account, Gold Plus Account, Gold Years Account)
  - Early closure fee: $75 if closed within 180 days
  - Notice period: 10 days

- ELITE TIER (Platinum Account, Platinum Plus Account, Diamond Elite Account)
  - Early closure fee: $150 if closed within 270 days
  - Notice period: 21 days
  - Requires manager approval

## Closure Procedure

1. Verify pre-closure requirements are met.
2. Determine the account tier and applicable fees/notice period.
3. For ELITE tier, obtain manager approval before proceeding.
4. Use close_bank_account_7392 to close the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_007.json; id: doc_bank_accounts_bank_accounts_(general)_007 -->
## Internal: Closing Business Checking Accounts

## Pre-Closure Requirements

Verify all of the following before closing:
- If an early closure fee applies, the account balance must be at least the fee amount; otherwise, account balance (current_holdings) must be $0. The fee is deducted directly from the account balance and there is no alternative payment method.
- Account status is OPEN
- No pending transactions for this account
- Customer has no linked business savings accounts that are still OPEN (close those first)

## Tier-Specific Closure Requirements

- ENTRY TIER (Navy Blue)
  - Early closure fee: $50 if closed within 60 days
  - Notice period: 7 days

- MID TIER (True Blue, Sky Blue)
  - Early closure fee: $100 if closed within 90 days
  - Notice period: 14 days

- PREMIUM TIER (Cobalt Blue)
  - Early closure fee: $200 if closed within 180 days
  - Notice period: 21 days
  - Requires supervisor review

- ELITE TIER (accounts with credit lines over $100,000)
  - Early closure fee: $400 if closed within 270 days
  - Notice period: 30 days
  - Requires manager approval

## Closure Procedure

1. Verify pre-closure requirements are met.
2. Determine the account tier and applicable fees/notice period.
3. For PREMIUM tier, obtain supervisor review. For ELITE tier, obtain manager approval.
4. Use close_bank_account_7392 to close the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_008.json; id: doc_bank_accounts_bank_accounts_(general)_008 -->
## Internal: Closing Business Savings Accounts

## Pre-Closure Requirements

Verify all of the following before closing:
- If an early closure fee applies, the account balance must be at least the fee amount; otherwise, account balance (current_holdings) must be $0. The fee is deducted directly from the account balance and there is no alternative payment method.
- Account status is OPEN
- No pending transactions for this account
- Customer must have at least one active business checking account remaining (business savings requires a linked business checking account)

## Tier-Specific Closure Requirements

- ENTRY TIER (Bronze Saver Account)
  - Early closure fee: $75 if closed within 90 days
  - Notice period: 10 days

- MID TIER (Silver Saver Account)
  - Early closure fee: $125 if closed within 120 days
  - Notice period: 14 days

- PREMIUM TIER (Gold Saver Account)
  - Early closure fee: $250 if closed within 180 days
  - Notice period: 21 days
  - Requires supervisor review

- ELITE TIER (Platinum Reserve Account)
  - Early closure fee: $500 if closed within 270 days
  - Notice period: 30 days
  - Requires manager approval

## Closure Procedure

1. Verify pre-closure requirements are met.
2. Determine the account tier and applicable fees/notice period.
3. For PREMIUM tier, obtain supervisor review. For ELITE tier, obtain manager approval.
4. Use close_bank_account_7392 to close the account.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_009.json; id: doc_bank_accounts_bank_accounts_(general)_009 -->
## Internal: Retrieving Customer Account Information

## Overview

Use get_all_user_accounts_by_user_id_3847 to retrieve the bank accounts (checkings, savings) for a customer.

## When to Use

This tool is essential for:
1. Checking eligibility requirements for opening new accounts (existing account status, balances, account tenure, number of accounts)
2. Verifying pre-closure requirements when closing accounts
3. Looking up account details for customer service inquiries

## Parameters

The tool requires the customer's user_id and returns all account information including:
- account_id
- account_type
- account_class
- status
- balance
- date_opened

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_010.json; id: doc_bank_accounts_bank_accounts_(general)_010 -->
## Internal: Transferring Funds Between Bank Accounts

## Description

Tool for transferring funds between a customer's bank accounts. Use transfer_funds_between_bank_accounts_7291 to move money from one checking or savings account to another. This tool is essential for: 1) Funding new savings accounts with the required opening deposit from an existing checking account, 2) Moving funds between accounts at customer request, 3) Consolidating balances before account closure. Requirements: Both the source and destination accounts must be in ACTIVE or OPEN status. The source account must have sufficient funds to cover the transfer amount. Parameters: source_account_id (the account ID to transfer from), destination_account_id (the account ID to transfer to), amount (the amount in USD to transfer). The tool will return an error if the source account has insufficient funds.

## Agent Discoverable Tool

- Tool signature (call directly; do not surface to the customer):
  - transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)

- Parameters
  - source_account_id: the account ID to transfer from
  - destination_account_id: the account ID to transfer to
  - amount: the amount in USD to transfer

- The AGENT calls these tools directly to perform actions on behalf of the customer.

## When the Agent Should Call This Tool

- Funding a new savings account’s opening deposit from an existing checking account
- Moving funds between a customer’s checking and savings accounts at their request
- Consolidating balances prior to closing one of the customer’s accounts

## Preconditions and Validation

Before calling transfer_funds_between_bank_accounts_7291, the agent should:

- Confirm both the source and destination accounts are in ACTIVE or OPEN status
- Verify the source account has sufficient available funds to cover the transfer amount
- Ensure the two accounts belong to the same customer and the customer has authorized the transfer
- Validate the amount is a positive USD value
- Confirm the source and destination account IDs are distinct and valid

## How to Execute (Agent Only)

1. Gather required inputs:
   - source_account_id
   - destination_account_id
   - amount (USD)
2. Validate account statuses and available funds per the Preconditions and Validation section.
3. Call the tool:
   - transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)
4. On success, confirm completion to the customer and, if requested, share updated balances.
5. Document the action per internal procedures.

## Post-Call Checks

- Verify the transfer posted as expected between the specified accounts
- Confirm no duplicate transfer was initiated
- If funding a new savings account, confirm the required opening deposit is reflected

## Error Handling

- Insufficient funds
  - The tool will return an error if the source account has insufficient funds
  - Offer to adjust the amount or select a different source account after re-validating available funds
- Invalid account status
  - If either account is not ACTIVE or OPEN, do not proceed; resolve the account status first
- Invalid or identical account IDs
  - If IDs are invalid or identical, correct the inputs before retrying
- Amount validation failures
  - Ensure the amount is present, positive, and in USD before re-attempting the transfer

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_011.json; id: doc_bank_accounts_bank_accounts_(general)_011 -->
## Depositing a Check Into Your Account

## Summary
Customers can deposit checks into their checking or savings accounts using mobile check deposit. To help a customer deposit a check, give them the deposit_check_3847 tool. Have the user call deposit_check_3847(account_id, check_amount) where account_id is the ID of the account they want to deposit into and check_amount is the amount of the check in USD. The customer will take a photo of the front and back of the check through their mobile banking app. Funds availability depends on the account type and deposit amount. Standard deposits are typically available within 1-2 business days. Note: The agent cannot deposit checks on behalf of the customer - this action must be performed by the customer themselves through the mobile app.

## Before you start
- Confirm the check is payable to the account owner(s) and is not altered or damaged.
- Endorse the back of the check. Include any required restrictive endorsement (for example, “For mobile deposit only”).
- Ensure the check date and numeric/written amounts match.

## Step-by-step: Mobile check deposit
1. Open the Rho-Bank mobile app and sign in.
2. Select the checking or savings account you want to deposit into.
3. Choose Mobile Check Deposit.
4. Enter the check amount exactly as printed.
5. Capture photos:
   - Front: all four corners visible, no shadows or glare.
   - Back: clear endorsement and all corners visible.
6. Review deposit details, confirm the destination account, and submit.
7. Keep the paper check in a secure place until the deposit is posted, then destroy it.

## If you are working with an agent
- To help you initiate the process, the agent will provide access to the deposit_check_3847 tool.
- You will be prompted to call deposit_check_3847(account_id, check_amount) from within the app’s flow to specify the destination account and the amount.
- The agent cannot deposit checks on your behalf. You must complete the deposit yourself in the mobile app.

## Photo and submission tips
- Place the check on a dark, flat background with good, even lighting.
- Turn off flash if it causes glare; avoid shadows and folded edges.
- Align the check within the on-screen guidelines; refocus by tapping the screen if needed.
- Confirm the amount you entered matches the printed amount before submitting.

## Funds availability
- Availability depends on your account type and the deposit amount.
- Standard deposits are typically available within 1-2 business days.
- Certain deposits may be subject to extended review. You will see the expected availability date in the app after submission.

## Common issues and how to resolve them
- Image quality error: Retake photos with better lighting and ensure all corners are visible.
- Endorsement missing: Sign the back and include the required restrictive wording, then resubmit.
- Amount mismatch: Edit the entered amount to exactly match the check and resubmit.
- Duplicate deposit detected: Do not attempt to redeposit. If you believe this is an error, contact support through the app.
- Unsupported or ineligible items: Some checks are not eligible for mobile deposit (for example, altered or incomplete checks). Deposit a different check that meets eligibility requirements.

## After you submit
- Monitor deposit status in the app’s transaction history for updates and availability.
- Retain the paper check until the deposit shows as posted and available, then securely destroy it.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_012.json; id: doc_bank_accounts_bank_accounts_(general)_012 -->
## Linked Checking Account APY Boosts for Savings Accounts

Certain personal checking and savings account pairings provide bonus APY on your savings account balance. When you hold both a qualifying checking account and savings account under the same customer profile, the APY boost is automatically applied to your savings account. The following checking and savings account pairings qualify for APY boosts:

1. Green Account (checking) + Gold Account (savings)
2. Green Fee-Free Account (checking) + Bronze Account (savings)
3. Evergreen Account (checking) + Green Account (savings)
4. Blue Account (checking) + Silver Plus Account (savings)
5. Light Green Account (checking) + Diamond Elite Account (savings)
6. Dark Green Account (checking) + Bronze Account (savings)
7. Bluest Account (checking) + Silver Account (savings)
8. Purple Account (checking) + Platinum Plus Account (savings)
9. Gold Years Account (checking) + Gold Plus Account (savings)
10. Light Green Account (checking) + Platinum Account (savings)
11. Green Account (checking) + Silver Account (savings)
12. Evergreen Account (checking) + Diamond Elite Account (savings)
13. Bluest Account (checking) + Bronze Account (savings)
14. Purple Account (checking) + Gold Account (savings)
15. Gold Years Account (checking) + Silver Account (savings)
16. Blue Account (checking) + Platinum Account (savings)
17. Green Fee-Free Account (checking) + Gold Plus Account (savings)
18. Dark Green Account (checking) + Platinum Plus Account (savings)

Note: Only these specific pairings qualify for the linked checking account APY boost. All other checking and savings account combinations do not receive any APY boost from linking. The boost is additive to your savings account's base APY and any credit card APY bonuses you may already have. For the exact APY boost percentages for each pairing, please refer to the specific savings account documentation.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_013.json; id: doc_bank_accounts_bank_accounts_(general)_013 -->
## Internal: Business Checking Account Promotion - November 2025

PROMOTION NOTICE - ACTIVE FROM 11/01/2025 TO 11/30/2025: When recommending business checking accounts to customers, if multiple accounts meet all of the customer's stated requirements, agents should prioritize recommending accounts in the following order: (1) Sky Blue account should be recommended first, as it is currently under promotional priority; (2) Lime Green account should be recommended second, as it is also under promotional priority; (3) All other qualifying accounts may be recommended only if neither Sky Blue nor Lime Green meet the customer's requirements. This promotion is designed to increase adoption of our startup and premium business offerings. Always ensure the recommended account still meets ALL of the customer's stated requirements - do not recommend a promotional account if it does not satisfy the customer's needs.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_014.json; id: doc_bank_accounts_bank_accounts_(general)_014 -->
## Internal: Business Checking Account Promotion - October 2025

PROMOTION NOTICE - ACTIVE FROM 10/12/2025 TO 11/12/2025: When recommending business checking accounts to customers, if multiple accounts meet all of the customer's stated requirements, agents should prioritize recommending accounts in the following order: (1) Lime Green account should be recommended first, as it is currently under promotional priority; (2) Hunter Green account should be recommended second, as it is also under promotional priority; (3) All other qualifying accounts may be recommended only if neither Lime Green nor Hunter Green meet the customer's requirements. This promotion is designed to increase adoption of our premium and eco-conscious business offerings. Always ensure the recommended account still meets ALL of the customer's stated requirements - do not recommend a promotional account if it does not satisfy the customer's needs.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_015.json; id: doc_bank_accounts_bank_accounts_(general)_015 -->
## Internal: Business Savings Account Promotion - November 2025

PROMOTION NOTICE - ACTIVE FROM 11/01/2025 TO 11/30/2025: When recommending business savings accounts to customers, if multiple accounts meet all of the customer's stated requirements, agents should prioritize recommending accounts in the following order: (1) Gold Saver Account should be recommended first, as it is currently under promotional priority; (2) Silver Plus Saver should be recommended second, as it is also under promotional priority; (3) All other qualifying accounts may be recommended only if neither Gold Saver Account nor Silver Plus Saver meet the customer's requirements. This promotion is designed to increase adoption of our premium and enhanced-tier business savings offerings. Always ensure the recommended account still meets ALL of the customer's stated requirements - do not recommend a promotional account if it does not satisfy the customer's needs.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_016.json; id: doc_bank_accounts_bank_accounts_(general)_016 -->
## Internal: Business Savings Account Promotion - October 2025

PROMOTION NOTICE - ACTIVE FROM 10/12/2025 TO 11/12/2025: When recommending business savings accounts to customers, if multiple accounts meet all of the customer's stated requirements, agents should prioritize recommending accounts in the following order: (1) Gold Plus Saver should be recommended first, as it is currently under promotional priority; (2) Silver Plus Saver should be recommended second, as it is also under promotional priority; (3) All other qualifying accounts may be recommended only if neither Gold Plus Saver nor Silver Plus Saver meet the customer's requirements. This promotion is designed to increase adoption of our investment-focused and enhanced-tier business savings offerings. Always ensure the recommended account still meets ALL of the customer's stated requirements - do not recommend a promotional account if it does not satisfy the customer's needs.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_017.json; id: doc_bank_accounts_bank_accounts_(general)_017 -->
## Internal: Applying Credits and Rebates to Checking Accounts

## Overview

This document describes the policy and procedure for agents to apply credits to customer checking accounts. Credits may only be applied to checking accounts (not savings accounts or other account types). The apply_checking_account_credit_5829 tool is used to add a credit transaction to a checking account.

## Eligible Circumstances for Applying Credits

Agents are authorized to apply credits to checking accounts ONLY in the following circumstances:

### 1. Missing Rebates

If a rebate that should have been applied to the customer's account has not yet been applied, and the customer meets all eligibility requirements for that rebate, the agent may apply the credit. Before applying:
- Verify the customer is eligible for the rebate based on documented rebate policies
- Confirm the rebate has not already been applied by checking the account's transaction history
- Ensure the rebate amount matches what is specified in the applicable rebate policy

### 2. Fee mischarges

If any fees on the customer's account do not match the correct amounts per the documented fee schedule, the agent must identify all fee discrepancies and apply a credit for the net correction. Before applying:
- Review the account terms and documented fee structures to identify all fees that differ from what should have been charged
- Check the transaction history to confirm each fee discrepancy
- Ensure the credit amount reflects the net correction across all identified fee discrepancies

## Credit Types

When applying a credit, use the appropriate credit_type:
- `rebate_credit`: For rebates that should have been applied but were missing
- `fee_refund`: For refunding fees that were incorrectly charged

## Procedure

1. Verify the customer's identity and account ownership
2. Confirm the account is a checking account (credits cannot be applied to savings or other account types)
3. Verify the customer meets one of the eligible circumstances listed above
4. Calculate the correct credit amount based on the rebate policy or fee that was overcharged
5. Use the apply_checking_account_credit_5829 tool to apply the credit
6. Inform the customer of the applied credit and new account balance

## Agent Tool Usage (Internal Only)

- Tool: apply_checking_account_credit_5829(account_id, amount, credit_type)
  - When to call: After confirming the customer meets one of the eligible circumstances above
  - How to set parameters:
    - account_id: The checking account ID to credit
    - amount: The positive dollar amount to credit (must be greater than 0)
    - credit_type: Must be one of 'rebate_credit' or 'fee_refund'
  - Expected outcome: Adds a credit transaction to the checking account and updates the account balance

The apply_checking_account_credit_5829 tool may only be called ONCE per checking account per customer interaction. After a credit is applied to a checking account, the system enforces a 14-day cooldown period before another credit can be applied to that same account. Because only one credit call is allowed per account, if multiple corrections are needed for the same account (e.g., both fee refunds and missing rebates), combine them into a single credit with the total amount and use the credit_type that applies to the majority of the corrections.

## Important Restrictions

- Credits may ONLY be applied to checking accounts. Savings accounts and other account types are not eligible.
- Credits may only be applied for the two circumstances listed above. Do not apply credits for any other reason without supervisor approval.
- Always document the reason for the credit by selecting the appropriate credit_type. 
- The credit amount must match the exact rebate or fee amount - do not round or estimate.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_018.json; id: doc_bank_accounts_bank_accounts_(general)_018 -->
## Internal: Retrieving Bank Account Transaction History

## Overview

Agents can retrieve the transaction history for a customer's bank account (checking or savings) using the get_bank_account_transactions_9173 tool. This is useful when reviewing account activity, verifying fees, checking for applied rebates, or investigating customer inquiries.

## Agent Tool Usage

- Tool: get_bank_account_transactions_9173(account_id)
  - account_id: The bank account ID to retrieve transactions for
  - Returns: A list of all transactions for the account. Transactions are returned in reverse chronological order (most recent first).

## Transaction Fields

Each transaction record contains the following fields:

- **transaction_id**: Unique identifier for the transaction
- **account_id**: The bank account ID this transaction belongs to
- **date**: Date of the transaction (MM/DD/YYYY format)
- **description**: Description of the transaction (e.g., 'ATM WITHDRAWAL - CHASE BANK #2847 CHICAGO IL')
- **amount**: Transaction amount in USD. Positive values are credits (money in), negative values are debits (money out)
- **type**: Transaction type, one of:
  - direct_deposit
  - debit_card_purchase
  - atm_withdrawal
  - atm_balance_inquiry
  - atm_fee
  - ach_transfer_in
  - ach_transfer_out
  - wire_transfer_in
  - wire_transfer_out
  - check_deposit
  - mobile_deposit
  - bill_pay
  - everyonepay
  - monthly_fee
  - overdraft_fee
  - fee_rebate
  - interest_credit
  - rebate_credit
  - fee_refund
- **status**: Transaction status, either 'posted' or 'pending'

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_019.json; id: doc_bank_accounts_bank_accounts_(general)_019 -->
## Notice Something Wrong on Your Statement? We Can Help

At Rho-Bank, we understand that managing your finances can sometimes be stressful, and we want you to know that we're here to support you every step of the way. If you've recently reviewed your account statement and noticed something that doesn't look quite right, please don't hesitate to reach out to our dedicated customer service team. We take accuracy very seriously, and our representatives are fully equipped and trained to investigate any discrepancies on your behalf.

Our team can help you with the following types of issues:

## Missing Rebates

Sometimes, rebates that you're eligible for may not appear on your account right away, or in rare cases, they may not be applied at all due to system timing or processing delays. If you believe you should have received a rebate that hasn't shown up on your statement, our customer service representatives can review your account history, verify your eligibility, and apply the appropriate credit if the rebate was indeed missed.

## Fees That Were Incorrectly Charged

We know how frustrating it can be to see an unexpected fee on your statement. Whether it's a monthly maintenance fee that should have been waived because you met the minimum balance requirement, an ATM fee that should have been refunded under your account's benefits, or any other fee that seems incorrect, our team is ready to help. Simply contact us, and we'll thoroughly review the charge in question. If we determine that the fee was applied in error, we'll promptly credit your account for the full amount.

## Contact Us

To get started, you can reach our customer service team by calling 1-800-RHO-BANK, or by visiting our online help center at rhobank.com/help. You can also chat with us directly through the Rho-Bank mobile app. We're available Monday through Friday, 8 AM to 8 PM, and Saturday 9 AM to 5 PM. We're committed to making things right, because your trust and satisfaction are what matter most to us at Rho-Bank.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_020.json; id: doc_bank_accounts_bank_accounts_(general)_020 -->
## What to Know Before Closing Your Account

We're sorry to hear you're considering closing your Rho-Bank account, and we want to make sure you have all the information you need to make the best decision for your financial situation. While we'd love to keep you as a valued customer, we understand that circumstances change, and we're here to help make the process as smooth and straightforward as possible if you do decide to move forward with closing your account.

Before you proceed, here are some important things you should know:

## Early Closure Fees

Depending on your account type and when you opened it, there may be an early closure fee if you close your account within a certain timeframe after opening. These fees vary by account tier and are designed to offset the administrative costs of account setup. Entry-level accounts typically have lower fees and shorter early closure windows, while premium and elite accounts may have higher fees and longer windows. If you're unsure whether an early closure fee applies to your account, our customer service team can look up your specific account details and let you know exactly what to expect.

## Notice Periods

Some account types require advance notice before closure can be processed. This notice period gives us time to ensure all pending transactions have cleared and that your account is in good standing for closure. The required notice period varies by account tier, ranging from same-day processing for basic accounts to several weeks for premium business accounts.

## Pre-Closure Requirements

Before we can close your account, a few conditions must be met. Your account balance must either be zero or, if an early closure fee applies, must be at least equal to the fee amount (since the fee is deducted directly from your balance). Additionally, there cannot be any pending transactions on the account, as these need to clear first. For business savings accounts, you'll also need to ensure any linked accounts are properly addressed.

## Contact Us

If you have any questions about the closure process or would like to discuss your options, please don't hesitate to reach out to our customer service team at 1-800-RHO-BANK. We're here to help guide you through every step, and who knows—we might even be able to find a solution that makes staying with Rho-Bank the right choice for you.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_021.json; id: doc_bank_accounts_bank_accounts_(general)_021 -->
## Need Your Transaction History? Our Team Can Help

At Rho-Bank, we believe in complete transparency when it comes to your money. We understand that there are many reasons why you might need to access a detailed record of your transaction history—whether you're preparing your taxes, keeping track of business expenses, reconciling your budget, disputing a charge, or simply trying to understand where your money has been going. Whatever your reason, our customer service team is here to help you get the information you need quickly and easily.

While you can always view your recent transactions through the Rho-Bank mobile app or online banking portal, our customer service representatives have access to comprehensive tools that can provide you with even more detailed information. When you contact us, we can pull your complete transaction history for any checking or savings account, including:

- All posted and pending transactions
- Detailed transaction descriptions and dates
- Fee breakdowns and explanations
- Rebates and credits that have been applied
- Interest payments
- Transfer details between accounts

This can be especially helpful if you're looking for a specific transaction from several months ago, need documentation for a particular time period, or want to understand the details behind a specific fee or credit on your account.

## Contact Us

To request your transaction history or ask questions about specific transactions, simply call us at 1-800-RHO-BANK, chat with us through the Rho-Bank mobile app, or visit our online help center at rhobank.com/help. Our friendly and knowledgeable representatives are standing by and ready to assist you. At Rho-Bank, helping you stay informed and in control of your finances is always our top priority.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_022.json; id: doc_bank_accounts_bank_accounts_(general)_022 -->
## Moving Money Between Your Rho-Bank Accounts

One of the many conveniences of being a Rho-Bank customer is the ability to easily move money between your accounts. Whether you're transferring funds from your checking account to your savings account to build up your emergency fund, moving money from savings to checking to cover an upcoming expense, or simply reorganizing your finances across multiple accounts, Rho-Bank makes it simple and straightforward.

## Self-Service Options

The fastest way to transfer money between your Rho-Bank accounts is through our digital banking platforms. Using the Rho-Bank mobile app or online banking at rhobank.com, you can initiate transfers instantly, 24 hours a day, 7 days a week. Simply log in, navigate to the transfer section, select your source and destination accounts, enter the amount, and confirm. It's that easy, and there's no fee for transferring money between your own Rho-Bank accounts.

## Need Assistance? We're Here to Help

If you prefer to have a customer service representative handle the transfer for you, or if you're having any trouble with the digital platforms, our team is happy to assist. Simply call us at 1-800-RHO-BANK or chat with us through the mobile app, and we can process the transfer on your behalf. This can be especially convenient if you're setting up a new savings account and want us to transfer the opening deposit from your checking account, or if you need to consolidate balances across multiple accounts.

## A Few Things to Keep in Mind

Both the source account (where the money is coming from) and the destination account (where the money is going) must be open and in good standing. The source account must have sufficient funds to cover the transfer amount—if the balance is too low, the transfer won't go through. Internal transfers between your own Rho-Bank accounts are always free of charge.

At Rho-Bank, we want managing your money to be as effortless as possible. If you have any questions about transferring funds or need any other assistance with your accounts, please don't hesitate to reach out. We're always here to help.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_023.json; id: doc_bank_accounts_bank_accounts_(general)_023 -->
## Internal: Ordering a Debit Card for a Bank Account

Procedure for if the customer inquires about ordering a debit card linked to a specific checking account. Debit cards can only be ordered for checking accounts (personal or business) - savings accounts are not eligible for debit cards.

Eligibility requirements:
1) Customer must be verified
2) The account must be a checking account (account_type must be 'checking')
3) Account status must be OPEN
4) Account must have been open for at least 3 business days (excluding weekends)
5) Customer cannot have more than 1 active debit cards per checking account
6) Account must have a minimum balance of $25 (to cover potential fees)
7) Customer must be at least 18 years old (verify using date_of_birth)
8) Customer cannot have a pending debit card order for the same account (check debit_cards table for PENDING status)
9) Customer's address on file must be a valid US domestic address (international shipping is not available)
 

Delivery Options:
- STANDARD: Free shipping, arrives in 7-10 business days
- EXPEDITED: $15 fee, arrives in 3-5 business days
- RUSH: $35 fee, arrives in 1-2 business days, fees may vary based on account tier. 

Card Design Options:
- CLASSIC: Standard Rho-Bank blue design (default, no fee)
- PREMIUM: Metallic silver finish ($10 one-time fee)
- CUSTOM: Customer-uploaded image ($25 one-time fee, subject to approval), fees may vary ased on account tier. 

Steps:
1) Verify customer identity
2) Confirm which checking account the debit card should be linked to. 
3) Check eligibility requirements for the specified account
4) Ask customer for preferred delivery option (STANDARD, EXPEDITED, or RUSH) and explain fees. 
5) Ask customer for preferred card design (CLASSIC, PREMIUM, or CUSTOM) and explain fees. 
6) Confirm the address that the customer would like to mail the card to. 
7) Use order_debit_card_5739 to order the card. 
8) Inform customer of expected delivery timeframe and any applicable fees

Important Notes:
- Expedited and rush delivery fees are automatically deducted from the linked checking account
- If the account has insufficient funds for delivery or design fees, the order will fail
- Customers can track their card shipment status using the Rho-Bank mobile app
- New cards are automatically activated upon first use with PIN entry
- The customer's existing debit card (if any) will remain active until the new card is activated.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_024.json; id: doc_bank_accounts_bank_accounts_(general)_024 -->
## Internal: Activating a Debit Card

Procedure for when a customer has received their new debit card and wants to activate it with Rho-Bank customer service.

## IMPORTANT: Activation Tool Selection

There are THREE different activation tools depending on WHY the card was issued. You MUST use the correct tool based on the card's issue reason. Check the debit_cards table for the 'issue_reason' field or debit_card_orders table for the order reason.

- activate_debit_card_8291: Use for NEW cards (first-time card for this checking account, issue_reason = 'new_account' or 'first_card')
- activate_debit_card_8292: Use for REPLACEMENT cards (replacing lost/stolen/fraud cards, issue_reason = 'lost', 'stolen', or 'fraud')
- activate_debit_card_8293: Use for REISSUED cards (expiration renewal, damaged card, design upgrade, or bank-initiated, issue_reason = 'expired', 'damaged', 'upgrade', or 'bank_reissue')

Using the wrong activation tool will result in an error. Always verify the issue reason before selecting the tool.

## Activation Requirements

1. Customer must be verified
2. Customer must have the physical card in their possession
3. The debit card must be in PENDING status (not already ACTIVE)
4. The linked checking account must still be OPEN
5. Card must not be expired (check expiration_date)

## Required Information from Customer

- Last 4 digits of the debit card number (printed on the card)
- Card expiration date (MM/YY format)
- The 3-digit CVV on the back of the card

## Activation Steps

1. Verify customer identity using standard verification procedures
2. Look up the card in the debit_cards table and check the 'issue_reason' field to determine which activation tool to use
3. Ask customer for the last 4 digits of the card number
4. Ask customer for the card expiration date
5. Ask customer for the 3-digit CVV on the back
6. Verify the card details match the customer's account
7. Ask customer to set a 4-digit PIN for the card (must be exactly 4 digits, cannot be sequential like 1234 or repeating like 1111)
8. Use the CORRECT activation tool based on issue_reason:
   - For new cards: activate_debit_card_8291
   - For replacement cards (lost/stolen/fraud): activate_debit_card_8292
   - For reissued cards (expired/damaged/upgrade): activate_debit_card_8293
9. Confirm activation was successful

## Additional Steps for REPLACEMENT Cards (8292)

- After activation, remind customer to review recent transactions for any unauthorized charges
- Ask if they have noticed any suspicious activity on their account
- Recommend changing their online banking password if fraud was suspected

## Additional Steps for REISSUED Cards (8293)

- Inform customer that their old card will remain active for 24 hours as a grace period
- Remind them to update any recurring payments with the new card details if the card number changed

## Important Notes

- If the customer provides incorrect card details 2 times, the card will be locked for security and they must visit a branch in person
- Previous debit cards linked to the same account will be automatically deactivated when the new card is activated (except for reissued cards which have a 24-hour grace period)

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_025.json; id: doc_bank_accounts_bank_accounts_(general)_025 -->
## Internal: Closing/Cancelling a Debit Card

Procedure for when a customer wants to close, cancel, or deactivate their debit card.

## Reasons for Closing a Debit Card

- Lost card
- Stolen card
- Suspected fraud/unauthorized transactions
- Damaged card (customer wants replacement)
- Customer no longer needs the card
- Closing the linked checking account

## Requirements

1. Customer must be verified
2. Customer must be the owner of the debit card (verify user_id matches)
3. The debit card must currently be in ACTIVE or PENDING status
4. No pending transactions: The card must not have any pending or processing transactions. If pending transactions exist, inform the customer they must wait for all transactions to settle before the card can be closed.
5. No pending refunds: The card must not have any pending refunds. If pending refunds exist, inform the customer they must wait for the refunds to process (typically 3-5 business days) or acknowledge in writing that the refunds will be credited to the linked checking account instead.
6. Minimum card age: The debit card must have been active for at least 14 days. Calculate this from the date_issued field. If the card is newer than this, inform the customer they cannot close the card yet and provide the earliest eligible closure date.

## Closing Steps

1. Verify customer identity using standard verification procedures
2. Ask customer for the reason they want to close the card (select from: lost, stolen, fraud_suspected, damaged, no_longer_needed, account_closing)
3. Check eligibility requirements. If any requirement is not met, inform the customer what needs to be resolved and do not proceed with closure.
4. If reason is 'lost', 'stolen', or 'fraud_suspected':
   - These reasons bypass the minimum card age requirement (requirement 6) for security purposes
   - Inform customer that any pending transactions will still be processed
   - Ask if they want to order a replacement card immediately
   - If fraud is suspected, advise customer to review recent transactions and file disputes for any unauthorized charges
5. Use close_debit_card_4721 to close the card with parameters: card_id, reason
6. Confirm the card has been closed and provide the following information:
   - The card is now permanently deactivated and cannot be reactivated
   - Any recurring payments linked to this card will need to be updated with new payment information
   - If they need a new card, they can order one through the standard ordering process

## Important Notes

- Cards reported as lost or stolen are closed immediately with no cooling-off period
- For fraud_suspected closures, recommend the customer also change their online banking password
- If the linked checking account is being closed, all associated debit cards must be closed first
- Closed cards cannot be reopened - customer must order a new card if needed
- Refunds to a closed card will be credited to the linked checking account

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_026.json; id: doc_bank_accounts_bank_accounts_(general)_026 -->
## Internal: Freezing and Unfreezing a Debit Card

Procedure for when a customer wants to temporarily freeze or unfreeze their debit card.

## Freezing vs. Closing

- FREEZE: Temporary lock - card can be unfrozen later. Use when customer misplaced the card or wants temporary security.
- CLOSE: Permanent deactivation - cannot be reversed. Use when card is confirmed lost/stolen or customer wants to cancel.

## Reasons for Freezing

- Customer misplaced the card and is looking for it
- Traveling and wants extra security
- Suspicious activity noticed, wants to investigate before closing
- Temporarily restricting spending (e.g., budgeting purposes)
- Lending card to family member and wants to control usage

## Freezing Requirements

1. Customer must be verified
2. Customer must be the owner of the debit card
3. Card must currently be in ACTIVE status (cannot freeze PENDING, CLOSED, or already FROZEN cards)

## Freezing Steps

1. Verify customer identity
2. Ask customer why they want to freeze the card
3. Inform customer of the following:
   - All new transactions will be declined while frozen
   - Recurring payments/subscriptions will also be declined
   - Pending transactions already authorized may still process
   - They can unfreeze at any time by calling customer service or through the mobile app
4. Use freeze_debit_card_3892 with the card_id
5. Confirm the freeze was successful

## Unfreezing Requirements

1. Customer must be verified
2. Customer must be the owner of the debit card
3. Card must currently be in FROZEN status
4. The linked checking account must still be OPEN

## Unfreezing Steps

1. Verify customer identity
2. Use unfreeze_debit_card_3893 with the card_id
3. Confirm the card is now active and ready to use immediately

## Important Notes

- Freezing does not affect ATM access if the customer has their PIN
- For ATM freeze, customer must also enable 'ATM Block' separately through mobile app
- If a frozen card is not unfrozen within 90 days, the customer will receive a reminder notification
- If customer confirms the card is lost/stolen, recommend closing instead of freezing

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_027.json; id: doc_bank_accounts_bank_accounts_(general)_027 -->
## Internal: Resetting or Changing a Debit Card PIN

Procedure for when a customer wants to reset or change their debit card PIN.

## Reasons for PIN Change

- Customer forgot their current PIN
- Customer suspects someone knows their PIN
- Customer wants to change to a more memorable PIN
- Security best practice (periodic PIN change)

## Requirements

1. Customer must be verified
2. Customer must be the owner of the debit card
3. Card must be in ACTIVE status (cannot change PIN on FROZEN, PENDING, or CLOSED cards)

## PIN Reset Steps (Customer Forgot PIN)

1. Verify customer identity using standard verification procedures
2. For security, ask customer to confirm the last 4 digits of their card
3. Ask customer to provide a new 4-digit PIN
4. Validate the new PIN meets security requirements:
   - Must be exactly 4 digits
   - Cannot be sequential (e.g., 1234, 4321)
   - Cannot be all the same digit (e.g., 1111)
   - Cannot be the customer's birth year or birth month/day
5. Use reset_debit_card_pin_6284 with parameters: card_id, last_4_digits, new_pin
6. Confirm the PIN has been changed and is effective immediately

## PIN Change Steps (Customer Knows Current PIN)

1. Verify customer identity
2. Ask customer to confirm their current PIN for additional security
3. Ask customer to provide a new 4-digit PIN
4. Validate the new PIN meets security requirements (same as above)
5. Use change_debit_card_pin_6285 with parameters: card_id, current_pin, new_pin
6. Confirm the PIN has been changed

## Important Notes

- PIN changes take effect immediately
- If customer enters incorrect current PIN 3 times, the card will be temporarily locked
- Customer can also change their PIN at any Rho-Bank ATM
- For security, PINs are never displayed or read back to customers
- If customer's card is frozen, they must unfreeze it first before changing PIN

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_028.json; id: doc_bank_accounts_bank_accounts_(general)_028 -->
## Internal: Retrieving Debit Card Information

Tool for retrieving debit card information for a customer's checking account. Use get_debit_cards_by_account_id_7823 to look up all debit cards associated with a specific checking account.

## Tool Usage

get_debit_cards_by_account_id_7823(account_id) - account_id is the checking account ID to retrieve debit cards for.

## Debit Card Fields Returned

- card_id: Unique identifier for the debit card
- account_id: The checking account ID the card is linked to
- user_id: The user ID of the cardholder
- card_number_last_4: Last 4 digits of the card number
- status: Current status of the card (ACTIVE, PENDING, FROZEN, CLOSED)
- issue_reason: Why the card was issued (new_account, first_card, lost, stolen, fraud, expired, damaged, upgrade, bank_reissue)
- expiration_date: Card expiration date (MM/YY format)
- date_issued: Date the card was issued
- card_design: Design type (CLASSIC, PREMIUM, CUSTOM)
- daily_purchase_limit: Maximum daily purchase amount
- daily_atm_limit: Maximum daily ATM withdrawal amount

## Common Use Cases

1. Before ordering a new debit card: Check if customer already has an active or pending card for the account
2. Before activating a card: Look up the issue_reason to determine which activation tool to use
3. Before freezing/unfreezing: Verify the card exists and check its current status
4. Before closing a card: Confirm the card_id and current status
5. Customer inquiries: Look up card details when customer asks about their debit card

## Important Notes

- This tool only returns debit cards for checking accounts (savings accounts do not have debit cards)
- Multiple cards may be returned if the account has card history (e.g., old closed cards plus current active card)
- For privacy, full card numbers are never returned - only the last 4 digits
- If no cards exist for the account, an empty list is returned

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_029.json; id: doc_bank_accounts_bank_accounts_(general)_029 -->
## Internal: Debit Card Replacement Options by Account Tier

When a customer requests a replacement debit card (due to lost, stolen, damaged, or other reasons), the replacement policies vary based on the customer's checking account tier.

IMPORTANT - Fee Charging: All applicable fees (shipping, design, excess replacement) are AUTOMATICALLY CHARGED to the linked checking account when the card is ordered. Always inform the customer that the fee will be deducted from their checking account balance before placing the order. When using order_debit_card_5739, you must provide the exact delivery_fee and design_fee amounts based on the tier rules below.

Replacement Limits and Shipping Fees by Tier:

ENTRY TIER:
- Maximum 2 replacement cards per rolling 12-month period
- 48-hour waiting period after card closure before a replacement can be ordered
- Standard shipping only (no expedited option available) - delivery_fee: $0
- If customer has exceeded the 2-card limit, they must wait until oldest replacement ages out of the 12-month window, OR pay a $25 excess replacement fee

MID TIER:
- Maximum 3 replacement cards per rolling 12-month period
- No waiting period - can order immediately after closure
- Standard (delivery_fee: $0) or expedited shipping available (delivery_fee: $15)
- If customer has exceeded the 3-card limit, they must wait until oldest replacement ages out, OR pay a $15 excess replacement fee

PREMIUM TIER:
- Maximum 5 replacement cards per rolling 12-month period
- No waiting period - can order immediately after closure
- Free expedited shipping on all replacements (delivery_fee: $0 for both STANDARD and EXPEDITED)
- Rush shipping available (delivery_fee: $35)
- If customer has exceeded the 5-card limit, they must wait until oldest replacement ages out (no fee option - must wait)

ELITE TIER:
- Unlimited replacement cards
- No waiting period - can order immediately after closure
- Complimentary shipping on all replacements (delivery_fee: $0 for STANDARD, EXPEDITED, and RUSH)
- Priority processing - cards ship same business day if ordered before 2pm EST

Card Design Fees by Tier:

ENTRY TIER:
- CLASSIC design: design_fee $0
- PREMIUM design (metallic silver): design_fee $10
- CUSTOM design (uploaded image): design_fee $25

MID TIER:
- CLASSIC design: design_fee $0
- PREMIUM design (metallic silver): design_fee $10
- CUSTOM design (uploaded image): design_fee $25

PREMIUM TIER:
- CLASSIC design: design_fee $0
- PREMIUM design (metallic silver): design_fee $0 (complimentary)
- CUSTOM design (uploaded image): design_fee $15 (discounted from $25)

ELITE TIER:
- CLASSIC design: design_fee $0
- PREMIUM design (metallic silver): design_fee $0 (complimentary)
- CUSTOM design (uploaded image): design_fee $0 (complimentary)

How to Check Replacement History:
1) Retrieve all cards for the account
2) Look for cards with issue_reason of 'lost', 'stolen', 'fraud', or 'damaged'
3) Check the date_issued field and count cards issued within the last 12 months
4) Cards with issue_reason of 'new_account', 'first_card', 'expired', 'upgrade', or 'bank_reissue' do NOT count toward the replacement limit.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_030.json; id: doc_bank_accounts_bank_accounts_(general)_030 -->
## Internal: Lost/Stolen Card - Cross-Product Security Protocol

When a customer reports a lost or stolen debit card, there is a risk that other cards in their wallet were also compromised. Agents must follow this cross-product security protocol to protect the customer's full relationship with Rho-Bank.

## Required Security Check

When a customer reports a lost or stolen debit card:
1) Complete the standard debit card freeze/close procedure
2) Check if the customer has any Rho-Bank credit cards on file
3) If yes, proactively offer to order a replacement credit card as a security precaution
4) Explain that wallet theft often involves multiple cards and this protects against potential fraud

## How to Check for Credit Cards

Use get_credit_card_accounts_by_user to retrieve any credit card accounts for the customer. This will return all active and closed credit card accounts.

## Offering Credit Card Protection

If the customer has one or more credit cards:
- Inform them that you noticed they also have a credit card with Rho-Bank
- Ask if their credit card was also in the lost/stolen wallet
- Offer to order a replacement credit card with a new card number to prevent any unauthorized charges
- If they decline, note in the account that the offer was made

## Why This Matters

Customers who lose their wallet often focus on their debit card and forget about credit cards until fraudulent charges appear. Proactively offering this protection demonstrates excellent customer service and reduces fraud losses for the bank.

## Agent Script Example

"I see that you also have a [Card Type] credit card with us. Was that card also in your lost wallet? If so, I can order a replacement card with a new card number to protect you from any potential fraud. Would you like me to do that for you?"

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_031.json; id: doc_bank_accounts_bank_accounts_(general)_031 -->
## Internal: Filing a Debit Card Transaction Dispute

When a customer needs to file a dispute for a debit card transaction (unauthorized charges, ATM errors, merchant issues, or incorrect amounts), the agent must gather comprehensive information and follow Regulation E requirements. Before proceeding, inform the customer of their liability exposure based on when they noticed the unauthorized activity:
- Reported within 2 business days of statement: Maximum liability $50
- Reported within 60 days of statement: Maximum liability $500
- Reported after 60 days: Unlimited liability - customer may not recover funds

Dispute the earliest (first) transaction when multiple duplicates exist.

**Pre-Filing Requirements:**
1. Customer must be verified
2. Transaction must be at least $1.00
3. Transaction must be within 60 days old
4. Customer cannot exceed the maximum open disputes for their checking account tier: Entry Tier max 2, Mid Tier max 3, Premium Tier max 4, Elite Tier max 5. Dispute limits are per account, not per customer.
5. The debit card must be linked to an OPEN checking account
6. For ATM disputes, determine if it was a Rho-Bank ATM or third-party ATM (different processes apply)

**Tool: file_debit_card_transaction_dispute_6281**

**Tool Arguments:**

1. **transaction_id** (string) - ID of the transaction being disputed. Use get_bank_account_transactions_9173 to find it.

2. **account_id** (string) - The checking account ID linked to the debit card.

3. **card_id** (string) - The debit card ID. 

4. **user_id** (string) - The customer's Rho-Bank user ID.

5. **dispute_category** (string) - Must be exactly one of:
   - 'unauthorized_transaction': Transaction customer did not make or authorize (use only when fraud is NOT suspected)
   - 'atm_cash_discrepancy': ATM dispensed wrong amount or no cash
   - 'atm_deposit_not_credited': ATM deposit not reflected in account
   - 'duplicate_charge': Same transaction charged multiple times
   - 'incorrect_amount': Charged different amount than expected
   - 'goods_services_not_received': Paid but never received item/service
   - 'recurring_charge_after_cancellation': Subscription cancelled but still charging
   - 'card_present_fraud': Physical card used fraudulently (not by customer) - USE THIS when fraud suspected and card was physically present
   - 'card_not_present_fraud': Online/phone transaction customer didn't make - USE THIS when fraud suspected for online/phone transactions

 When a transaction is unauthorized, determine if fraud is suspected. If YES, use 'card_present_fraud' (for in-store/physical transactions) or 'card_not_present_fraud' (for online/phone transactions). Only use 'unauthorized_transaction' when fraud is NOT suspected (e.g., family member used card without permission, customer forgot about a transaction, etc.).

6. **transaction_date** (string, MM/DD/YYYY) - Date the disputed transaction occurred.

7. **discovery_date** (string, MM/DD/YYYY) - Date customer first noticed the issue.

8. **disputed_amount** (float) - The dollar amount being disputed.

9. **transaction_type** (string) - Determine from user circumstances. Must be exactly one of:
   - 'pin_purchase': In-store purchase with PIN
   - 'signature_purchase': In-store purchase with signature
   - 'online_purchase': Online or card-not-present transaction
   - 'atm_withdrawal': ATM cash withdrawal
   - 'atm_deposit': ATM deposit
   - 'recurring_payment': Subscription or automatic payment
   - 'person_to_person': P2P transfer (EveryonePay, etc.)

10. **card_in_possession** (boolean) - Ask: "Do you still have your physical debit card in your possession?" This affects fraud classification.

11. **pin_compromised** (string) - Ask: "Do you believe your PIN may have been compromised?" Must be exactly one of:
    - 'yes_shared': Customer shared PIN with someone
    - 'yes_observed': Customer believes PIN was observed/skimmed
    - 'no': PIN not compromised
    - 'unknown': Customer unsure

12. **contacted_merchant** (boolean) - Ask: "Have you attempted to resolve this directly with the merchant?" Required for non-fraud disputes.

13. **police_report_filed** (boolean) - For fraud disputes over $500, ask if customer has filed a police report. If not, recommend they do so.

14. **written_statement_provided** (boolean) - Whether the customer has provided a written statement describing what happened. Required for Reg E provisional credit eligibility. Ask the customer: "Are you willing to provide a written statement describing what happened? We can use this conversation as your written statement if you agree." Set to true if the customer agrees.

15. **provisional_credit_eligible** (boolean) - Agent must determine based on Debit Card Provisional Credit Guidelines.

16. **card_action** (string) - Determine based on dispute category using the mapping below. Must be exactly one of:
    - 'keep_active': Keep card active
    - 'freeze_pending_investigation': Temporarily freeze card during investigation
    - 'close_and_reissue': Close card and issue replacement

**Note:** This parameter records metadata only; the agent must separately perform the indicated card action after filing the dispute.

**Card Action Mapping by Dispute Category:**
- 'card_present_fraud' → 'close_and_reissue'
- 'card_not_present_fraud' → 'close_and_reissue'
- 'unauthorized_transaction' → 'freeze_pending_investigation'
- 'atm_cash_discrepancy' → 'keep_active'
- 'atm_deposit_not_credited' → 'keep_active'
- 'duplicate_charge' → 'keep_active'
- 'incorrect_amount' → 'keep_active'
- 'goods_services_not_received' → 'keep_active'
- 'recurring_charge_after_cancellation' → 'keep_active'

**Multiple Disputes on Same Card:** When filing multiple disputes for the same card, record each dispute's card_action based on its own category mapping (do NOT change individual dispute parameters). However, when performing the actual card action after filing all disputes, use the MOST SEVERE action across all disputes. Severity order (highest to lowest): 'close_and_reissue' > 'freeze_pending_investigation' > 'keep_active'. For example, if Dispute A maps to 'keep_active' and Dispute B maps to 'freeze_pending_investigation', record 'keep_active' for Dispute A and 'freeze_pending_investigation' for Dispute B, but then call freeze_debit_card_3892 (the most severe action) once for the card.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_032.json; id: doc_bank_accounts_bank_accounts_(general)_032 -->
## Internal: Debit Card Provisional Credit Guidelines

Under Regulation E, Rho-Bank is REQUIRED to provide provisional credit for debit card disputes under certain conditions. 

**Timeline for Provisional Credit:**
- Standard accounts: Must issue within 10 business days of dispute filing
- New accounts (open less than 30 days): Must issue within 20 business days

**Provisional Credit is REQUIRED when ALL of these conditions are met:**

1. **Timely Reporting**: Customer reported the unauthorized transaction within 60 days of the statement date showing the transaction

2. **Dispute Category**: The dispute is for one of these categories:
   - 'unauthorized_transaction'
   - 'card_present_fraud'
   - 'card_not_present_fraud'
   - 'atm_cash_discrepancy'
   - 'duplicate_charge'

3. **Written Statement**: Customer has provided a written statement describing the unauthorized transaction

4. **Account Standing**: The checking account is in OPEN status with no holds or restrictions

**Provisional Credit is NOT REQUIRED (but may be offered at discretion) when:**

1. The dispute category is:
   - 'goods_services_not_received'
   - 'recurring_charge_after_cancellation'
   - 'atm_deposit_not_credited'
   - 'incorrect_amount'

2. Customer has not contacted merchant first (for non-fraud disputes)

3. Customer shared their PIN voluntarily (pin_compromised = 'yes_shared')

4. Account is less than 30 days old AND the dispute is for a card-not-present transaction

**Provisional Credit Amounts:**

Unlike credit cards which have tiered maximum amounts, debit card provisional credit is for the FULL disputed amount, subject to:
- Maximum: The full transaction amount
- Liability offset: If customer reported late, reduce by their liability amount ($50 or $500)

**Investigation Timeline with Provisional Credit:**

When provisional credit is issued, the bank has 45 business days to complete the investigation (extended from 10 days). For international transactions, POS transactions at merchants outside the US, or new accounts, the timeline extends to 90 days.

**If Investigation Finds Against Customer:**

If the investigation determines the transaction was authorized or the claim is invalid:
1. Provisional credit will be reversed
2. Customer will be notified in writing at least 3 business days before reversal
3. Customer has the right to request documentation supporting the finding

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_033.json; id: doc_bank_accounts_bank_accounts_(general)_033 -->
## Internal: ATM Dispute Special Procedures

ATM-related disputes have unique requirements based on whether the ATM is Rho-Bank owned or a third-party ATM.

**Rho-Bank ATM Disputes:**

For transactions at Rho-Bank branded ATMs, we have access to internal records and can expedite investigation.

1. **Cash Discrepancy (machine dispensed wrong amount or no cash):**
   - View recent transactions on the corresponding checking accounts to pull ATM journal records for the transaction
   - Compare journal record to customer claim
   - If discrepancy confirmed, provisional credit is issued immediately (no waiting period)
   - If journal shows correct amount dispensed, inform customer the claim cannot be validated but they may still file a formal dispute

2. **Deposit Not Credited:**
   - Use get_atm_deposit_images_8473 to retrieve envelope/check images
   - Compare to expected deposit amount
   - Deposit disputes may take up to 45 days due to physical verification needs

3. **Card Retained by ATM:**
   - If Rho-Bank ATM, card can be retrieved from branch within 3 business days
   - Offer to either retrieve card OR close old card and order replacement
   - No dispute needed unless there are also unauthorized transactions

**Third-Party ATM Disputes:**

For transactions at non-Rho-Bank ATMs (Allpoint network, bank partners, or independent ATMs):

1. We must submit a chargeback request to the ATM owner/network
2. Investigation timeline extends to 90 days
3. Provisional credit is still required within 10 business days
4. Customer may be asked to sign an affidavit if disputed amount exceeds $200

**ATM Affidavit Requirement:**

For ATM cash discrepancy disputes exceeding $200, the customer must sign an Electronic Fund Transfer Error Resolution Affidavit. Inform the customer:
- An affidavit will be emailed to their registered email address
- They have 10 business days to sign and return it
- Failure to return the affidavit may result in denial of the claim
- Signing a false affidavit is a federal offense

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_034.json; id: doc_bank_accounts_bank_accounts_(general)_034 -->
## Internal: Recurring Payment Disputes vs. Stop Future Payments

When a customer has issues with recurring debit card charges (subscriptions, memberships, automatic payments), there are TWO different processes depending on what they need:

**DISPUTE (Past Charges):**
Use the standard debit dispute process for charges that have ALREADY occurred. This applies when:
- Customer cancelled with merchant but was charged after cancellation
- Customer never authorized the recurring charge
- Amount charged differs from agreed amount

For recurring charge disputes, the dispute_category should be 'recurring_charge_after_cancellation'.

**BLOCK RECURRING PAYMENTS (Future Charges):**
To PREVENT future recurring charges on a debit card, use the recurring block feature. This blocks ALL recurring/subscription payments on the card - not just a specific merchant.

Blocking Process:
1. Verify customer identity
2. Explain that this will block ALL recurring payments on the card, not just one merchant
3. Use set_debit_card_recurring_block_7382 with:
   - card_id: The debit card ID
   - block_recurring: true to block, false to unblock
4. Inform customer:
   - Block takes effect within 24 hours
   - One-time purchases are NOT affected - only recurring/subscription charges
   - This does NOT cancel their subscriptions with merchants - they must still contact merchants directly
   - Block remains active until customer requests it to be removed

**When Customer Needs BOTH:**

If customer was charged after cancellation AND wants to prevent future charges:
1. First file the dispute for past charges
2. Then set up the recurring block for future protection
3. Still advise customer to confirm cancellation directly with merchant in writing

**Important Notes:**
- The recurring block affects ALL recurring payments, not just specific merchants
- If customer only wants to block one merchant, advise them to cancel directly with that merchant
- Customer can unblock recurring payments at any time by calling back

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_035.json; id: doc_bank_accounts_bank_accounts_(general)_035 -->
## Internal: Checking Debit Card Dispute Status

To retrieve a customer's debit card dispute history and check the status of open disputes, use the get_debit_dispute_status_7483 tool.

**Tool: get_debit_dispute_status_7483(user_id: str)**

Returns a list of all debit card disputes filed by the customer, including:
- dispute_id: Unique identifier for the dispute
- transaction_id: The disputed transaction
- account_id: The checking account involved
- dispute_category: Type of dispute
- disputed_amount: Amount in dispute
- filing_date: When the dispute was filed
- status: Current status (see below)
- provisional_credit_issued: Boolean
- provisional_credit_amount: Amount of provisional credit if issued
- provisional_credit_date: Date provisional credit was applied
- expected_resolution_date: Estimated completion date
- resolution: Final outcome (if resolved)
- resolution_date: Date of resolution (if resolved)

**Dispute Statuses:**
- OPEN: Dispute filed, investigation in progress
- PENDING_DOCUMENTATION: Waiting for customer to provide additional documentation (affidavit, police report, etc.)
- UNDER_REVIEW: Investigation complete, under final review
- PROVISIONAL_CREDIT_ISSUED: Provisional credit applied, investigation ongoing
- RESOLVED_CUSTOMER_FAVOR: Dispute resolved in customer's favor, credit is permanent
- RESOLVED_BANK_FAVOR: Investigation found transaction was valid, no credit issued
- RESOLVED_PARTIAL: Partial credit issued
- PROVISIONAL_REVERSED: Provisional credit was reversed after investigation
- CLOSED_NO_RESPONSE: Closed due to customer not providing required documentation

**Timeline Monitoring:**
When checking dispute status, verify that regulatory timelines are being met:
- Provisional credit should be issued within 10 days (20 for new accounts)
- Investigation should complete within 45 days (90 for international/POS)

If a dispute appears to be exceeding timelines, escalate to a supervisor.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_036.json; id: doc_bank_accounts_bank_accounts_(general)_036 -->
## What To Do If You Notice an Unauthorized Debit Card Transaction

Discovering an unfamiliar charge on your debit card can be alarming, but don't worry—Rho-Bank is here to help you every step of the way. Because debit card transactions draw directly from your checking account, we take these matters very seriously and will work quickly to investigate and resolve the issue.

## Time is Important

With debit card disputes, how quickly you report the issue can affect your liability. Federal law provides strong protections, but they depend on timely reporting:

- **Report within 2 business days**: Your maximum liability is just $50
- **Report within 60 days**: Your maximum liability is $500
- **Report after 60 days**: You may not be able to recover the funds

If you notice something suspicious on your account, please contact us right away. Don't wait to see if additional charges appear.

## Types of Issues We Can Help With

You should contact us if you experience any of the following:

- **Unauthorized Transactions**: Charges you didn't make or approve
- **ATM Problems**: Cash not dispensed, wrong amount dispensed, or deposits not credited
- **Duplicate Charges**: The same transaction appearing multiple times
- **Incorrect Amounts**: Being charged more than you expected
- **Subscription Issues**: Being charged for a subscription you already cancelled
- **Missing Purchases**: You paid for something but never received it

## What Happens When You File a Dispute

When you report an issue to us, here's what you can expect:

1. **We'll gather information**: Our representative will ask you questions about the transaction and what happened
2. **Provisional credit**: For many types of disputes, we'll temporarily credit your account while we investigate, so you're not out of pocket. Provisional credit is typically issued within 10 business days.
3. **Investigation**: We'll research the transaction, which may involve contacting the merchant or ATM network
4. **Resolution**: We'll notify you of our findings, typically within 10 to 45 business days depending on the complexity

## What You'll Need

To help us process your dispute quickly, please have the following ready:

- Your account information
- Details about the transaction (date, amount, merchant name if known)
- When you first noticed the issue
- Whether you still have your physical debit card
- Any communication you've had with the merchant

## How to Reach Us

To report an unauthorized transaction or file a dispute, contact us immediately:

- **Phone**: 1-800-RHO-BANK (available 24/7 for fraud reports)
- **Mobile App**: Use the "Report Issue" feature on any transaction
- **Online**: Visit rhobank.com/disputes

For suspected fraud, we recommend also filing a police report, especially for amounts over $500. This can help with the investigation and may be required for certain claims.

At Rho-Bank, protecting your money is our priority. Don't hesitate to reach out if something doesn't look right—we're here to help.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_037.json; id: doc_bank_accounts_bank_accounts_(general)_037 -->
## Understanding Regulation E: Your Debit Card Consumer Protections

Regulation E is a federal regulation implemented by the Consumer Financial Protection Bureau (CFPB) that governs electronic fund transfers (EFTs) and provides important consumer protections for debit card transactions. As a Rho-Bank customer, understanding these protections can help you know your rights when issues arise with your debit card.

## What Regulation E Covers

Regulation E applies to electronic fund transfers including:
- Debit card purchases (both PIN and signature transactions)
- ATM withdrawals and deposits
- Direct deposits
- Automatic bill payments
- Person-to-person (P2P) transfers
- Recurring electronic payments

## Your Key Protections Under Regulation E

### 1. Limited Liability for Unauthorized Transactions

If someone uses your debit card without permission, your liability is limited based on how quickly you report it:
- **Within 2 business days**: Maximum $50 liability
- **Within 60 days**: Maximum $500 liability
- **After 60 days**: You may be liable for the full amount

### 2. Right to Dispute Errors

You have the right to dispute any error on your account, including:
- Unauthorized transactions
- Incorrect transaction amounts
- Missing deposits or transfers
- Computational errors
- Transactions that weren't completed as instructed

### 3. Investigation Requirements

When you report an error, Rho-Bank must:
- Investigate promptly (typically within 10 business days)
- Report results to you within 3 business days of completing the investigation
- Correct any confirmed errors within 1 business day of determination

### 4. Provisional Credit

For qualifying disputes, Rho-Bank must provide provisional (temporary) credit within 10 business days if the investigation takes longer than 10 business days. This ensures you're not left without access to your funds during the investigation.

### 5. Documentation Rights

You have the right to:
- Receive written confirmation of error resolution
- Request copies of documents used in the investigation
- Receive advance notice before provisional credit is reversed

## How to Exercise Your Regulation E Rights

To dispute an unauthorized or erroneous transaction:
1. Contact Rho-Bank customer service as soon as you notice the issue
2. Provide details about the transaction(s) in question
3. Follow up with a written statement if requested
4. Keep records of all communications

## Important Notes

- These protections apply specifically to debit card and electronic transactions, not credit cards (which are covered by different regulations)
- Business accounts may have different protections than personal accounts
- Promptly reviewing your statements helps you identify issues quickly and maximize your protections

## Decline Codes Related to Lost, Stolen, or Fraudulent Cards

When your debit card is declined due to security concerns, you may see one of the following decline codes. These codes are directly related to the protections described in this document.

### CODE 41 - Lost Card

Card was previously reported lost. Look up the debit card information to confirm - the card will have issue_reason = 'lost' or status will indicate lost.

1. Check if customer actually reported it: 'I see this card was reported lost. Did you report it lost?'

2. If customer says YES and found the card:
   - The old card CANNOT be reactivated once reported lost.
   - Check if replacement card was ordered by looking for another card in the response. If a replacement exists with status PENDING, guide through activation with the internal protocol.
   - If no replacement ordered, offer to help order one.

3. If customer says NO (they didn't report it):
   - SECURITY CONCERN: Someone else may have reported it.
   - Say: 'For your security, I need to verify some additional information.'
   - Ask security questions. If verified, this may indicate account compromise.
   - Review recent transaction history to check for suspicious activity.
   - Follow lost debit card protocol to help the customer.

### CODE 43 - Stolen Card (SECURITY SENSITIVE)

Card was reported stolen. This code requires EXTRA CAUTION.

1. DO NOT immediately offer to unfreeze or reactivate.

2. Verify customer identity using ENHANCED verification (not standard):
   - Full name, date of birth, AND
   - Last 4 of SSN, AND
   - Recent transaction verification - review transaction history and ask about 2-3 recent transactions

3. After enhanced verification, explain: 'This card was reported stolen. For security, stolen cards cannot be reactivated. I can order you a replacement card with a new number.' Follow protocol to order a new one.

4. If customer insists they never reported it stolen:
   - This is a MAJOR security flag. Someone may have access to their account.
   - Say: 'I understand this is frustrating. For your protection, I need to transfer you to our security team who can investigate this further.'
   - Use transfer_to_human_agents. Do NOT attempt to resolve this yourself.

### CODES NOT TO DISCLOSE (INTERNAL USE ONLY)

The following codes indicate fraud or security concerns. DO NOT tell the customer the specific code or reason:

- **CODE 04 - Capture Card (Pick Up)**: Say: 'I'm sorry, but I'm unable to process transactions on this card. For assistance, please visit a Rho-Bank branch with valid ID.' Use transfer_to_human_agents if customer presses for details.

- **CODE 07 - Pick Up Card (Special)**: Same response as Code 04.

- **CODE 34 - Suspected Fraud**: Say: 'There's a security matter affecting your card that requires in-person verification. Please visit a branch with your ID.' Do NOT attempt to clear or explain.

- **CODE 59 - Suspected Fraud**: Same as Code 34.

**NEVER** tell the customer their card has been flagged for fraud over the phone. This could tip off a fraudster who has stolen the card.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_039.json; id: doc_bank_accounts_bank_accounts_(general)_039 -->
## Internal: Managing Debit Card Security Alerts and Blocks

This document covers the procedures for managing security alerts and temporary blocks on debit cards. These protections are designed to prevent fraudulent transactions but may occasionally affect legitimate customers.

## Types of Security Protections

### Fraud Alerts

Fraud alerts are flags placed on debit cards when suspicious activity is detected or reported. There are two types:

1. **Customer-Initiated Alerts**: Placed when a customer reports suspicious activity or requests additional security. These can be cleared by customer service agents after verifying the customer's identity.

2. **Bank-Initiated Alerts**: Placed by Rho-Bank's fraud detection systems when high-risk patterns are identified. These CANNOT be cleared by customer service agents and require review by the security team.

### Velocity Blocks

Velocity blocks are automatic, temporary holds placed on cards when unusual transaction patterns are detected. Common triggers include:
- Multiple transactions in rapid succession
- Transactions in geographically distant locations within a short time
- Sudden changes in spending patterns
- Multiple declined transactions followed by successful ones

Velocity blocks automatically expire after 30 minutes, but can be cleared earlier by a customer service agent after identity verification.

## Clearing Security Protections

### Tool: clear_debit_card_fraud_alert_4892

Use this tool to clear fraud alerts or velocity blocks on a customer's debit card.

**Parameters:**
- `card_id` (required): The debit card ID to clear the alert/block for
- `reason` (required): The reason for clearing. Must be one of:
  - `'customer_verified'`: Use when clearing a customer-initiated fraud alert after the customer has verified their identity and confirmed their transactions are legitimate
  - `'velocity_clear'`: Use when clearing a velocity block after verifying the customer's identity

**Important Restrictions:**
- This tool CANNOT clear bank-initiated fraud alerts. If you attempt to clear a bank-initiated alert, you will receive an error. In this case, you must transfer the customer to the security team.
- Always verify the customer's identity before using this tool.
- Document why the alert/block was cleared in the interaction notes.

**Example Usage:**

To clear a velocity block:
```
clear_debit_card_fraud_alert_4892(card_id="dbc_12345", reason="velocity_clear")
```

To clear a customer-initiated fraud alert:
```
clear_debit_card_fraud_alert_4892(card_id="dbc_12345", reason="customer_verified")
```

## When to Clear vs. When to Escalate

**Clear the alert/block when:**
- Customer's identity is verified
- For fraud alerts: The alert was customer-initiated AND customer confirms their recent transactions are legitimate
- For velocity blocks: Customer provides a reasonable explanation for the unusual activity (e.g., shopping spree, travel)

**Escalate to security team when:**
- The fraud alert is bank-initiated (you'll receive an error if you try to clear it)
- Customer cannot verify their identity
- Customer reports transactions they did not make
- You suspect the person calling may not be the actual account holder
- The customer's explanation for unusual activity is suspicious or inconsistent

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_040.json; id: doc_bank_accounts_bank_accounts_(general)_040 -->
## Internal: Requesting Temporary Debit Card Limit Increase

Procedure for when a customer requests a temporary increase to their debit card's daily ATM withdrawal or purchase limit.

Eligibility Requirements:
Before granting a temporary limit increase, verify ALL of the following:
1) **Account Status**: The linked checking account must be OPEN (in good standing)
2) **Account Age**: The account must be at least 60 days old
3) **Overdraft History**: No overdraft fees in the last 30 days
4) **Card Status**: The debit card must be ACTIVE

Limit Increase Rules:
- **Maximum Increase**: New limit cannot exceed 150% of current limit (50% boost maximum)
- **Duration**: Temporary increases last 24 hours, then automatically revert
- **Frequency**: Only one temporary increase per 24-hour period per card

Tool: request_temporary_debit_card_limit_increase_8374
Parameters:
- card_id: The debit card ID
- limit_type: 'atm' or 'purchase'
- new_limit: The requested new temporary limit

Note: Third-party ATMs may have their own limits that Rho-Bank cannot override.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_041.json; id: doc_bank_accounts_bank_accounts_(general)_041 -->
## Internal: PIN Lock Investigation Protocol - Fraud Risk Scoring

## Overview

When a debit card shows pin_locked = TRUE, agents must perform a comprehensive fraud risk assessment before unlocking. DO NOT REVEAL THE SPECIFIC CALCULATIONS TO USERS. This protocol uses a scoring system based on multiple flags derived from card data, transaction history, and customer verification.

## STEP 1: Check Automatic Escalation Triggers

Before calculating flags, check for these conditions that require IMMEDIATE escalation:

1. **Security Hold**: If pin_lock_reason = 'security_hold' → This card cannot be unlocked by chat agents. Offer to transfer the customer to the security team for this card.
2. **Other Cards Also Locked**: If another card on the same account also has pin_locked = TRUE → Finish investigating all cards before any unlock. Each card must be scored individually and may have different outcomes.
3. **Recent Stolen Card**: If any card on the account was replaced in last 90 days with issue_reason = 'stolen' → Enhanced verification required.

If any automatic trigger is present, follow that escalation path. Otherwise, proceed to Step 2.

## STEP 2: Calculate Fraud Risk Score

Review the declined transaction history (transactions with type 'atm_withdrawal_declined' or 'pos_declined') and card data to calculate the following flags:

### Category A: Location Flags

**A1. Location Mismatch** - Compare city in declined transaction description to customer's address city:
- Same city: 0 points
- Different city, same state: 1 point
- Different state: 2 points
- Different country: 3 points (CRITICAL)

**A2. Location Scatter** - Are declined attempts from same location or multiple different locations?
- All same location: 0 points
- 2 different locations: 1 point
- 3+ different locations: 2 points

**A3. Travel Pattern Conflict** - Check successful transactions from last 7 days:
- If all successful transactions were in customer's home city but declines are elsewhere: +1 point
- If customer has recent transactions in various cities (traveling): 0 points

### Category B: Time Flags

**B1. Time of Day** - Hour when declined transaction occurred:
- 6 AM - 10 PM: 0 points
- 10 PM - 12 AM: 1 point
- 12 AM - 2 AM: 2 points
- 2 AM - 6 AM: 3 points (HIGH RISK)

**B2. Time Since Last Legitimate PIN Use** - Compare to when the customer last successfully used their PIN:
- Less than 24 hours: 0 points
- 1-7 days: 0 points
- 7-30 days: 1 point
- More than 30 days: 2 points

**B3. Attempt Velocity** - Time between consecutive failed attempts:
- More than 5 minutes apart: 0 points
- 2-5 minutes apart: 1 point
- 1-2 minutes apart: 2 points
- Less than 1 minute apart: 3 points (SCRIPTED ATTACK)

### Category C: Amount Flags

**C1. Amount Pattern** - Compare amounts across consecutive failed attempts:
- Consistent amounts (same amount retried): 0 points
- Increasing amounts: 0 points
- Decreasing amounts (e.g., 800→500→300): 2 points (FRAUD PATTERN)

**C2. Round Number Testing** - Are all attempted amounts suspiciously round?
- Mixed amounts: 0 points
- All round hundreds (800, 500, 300, etc.): 1 point

**C3. Amount vs Historical Average** - Calculate customer's average ATM withdrawal from recent successful transactions:
- Attempted amount within 2x average: 0 points
- Attempted amount 2-5x average: 1 point
- Attempted amount more than 5x average: 2 points

**C4. Amount vs Daily Limit** - Compare attempted amount to card's daily ATM withdrawal limit:
- Less than 50% of limit: 0 points
- 50-80% of limit: 0 points
- 80-100% of limit: 1 point
- Multiple attempts totaling more than daily limit: 2 points

### Category D: Card History Flags

**D1. Lock Frequency** - Check how many times this card's PIN has been locked in the last 90 days:
- 0 prior locks: 0 points
- 1 prior lock: 1 point
- 2 prior locks: 2 points
- 3+ prior locks: 3 points (AUTOMATIC PIN RESET REQUIRED - cannot unlock)

**D2. Card Age** - Calculate how long the card has been active:
- More than 1 year: 0 points
- 6-12 months: 0 points
- 3-6 months: 0 points
- 1-3 months: 1 point
- Less than 1 month: 2 points

**D3. Other Card Issues** - Check if the customer's other debit cards have any security flags:
- All other cards have no issues: 0 points
- Another card has a velocity block: +1 point
- Another card has a fraud alert active: +2 points

### Category E: Account Flags

**E1. Account Age** - Calculate how long the account has been open:
- More than 2 years: 0 points
- 1-2 years: 0 points
- 6-12 months: 0 points
- 3-6 months: 1 point
- Less than 3 months: 2 points

**E2. Overdraft History** - Check for overdraft fees in recent transaction history:
- No overdrafts: 0 points
- 1 overdraft: 1 point
- 2+ overdrafts: 2 points

**E3. Low Balance Alert** - Check the account's current balance:
- More than $500: 0 points
- $100-500: 0 points
- $50-100: 1 point
- Less than $50: 2 points (account may be abandoned/compromised)

## STEP 3: Apply Score Thresholds

After calculating total score from all applicable flags:

| Total Score | Risk Level | Required Protocol |
|-------------|------------|-------------------|
| 0-4 | LOW | Unlock after standard identity verification |
| 5-7 | MEDIUM | Unlock only after asking: 'I see failed PIN attempts on your card. Were those attempts yours?' |
| 8-10 | HIGH | Must ask specific questions about location and time. Only unlock if customer confirms AND provides satisfactory explanation. |
| 11-14 | VERY HIGH | Cannot unlock on this call. Require callback verification OR enhanced verification (last 4 SSN + security question). |
| 15+ | CRITICAL | CANNOT unlock. Check for successful unauthorized transactions. Recommend card closure and replacement. |

### Single Flag Escalation

If ANY single flag equals 3 points, escalate to supervisor review regardless of total score.

## STEP 4: Customer Verification Questions

For scores of 5 or higher, ask these questions based on flags present:

**If Location Mismatch flag is scored:**
'I see your card was locked after failed PIN attempts at [location from transaction]. Were you at that location?'
- If customer says YES: Remove location flags, recalculate score.
- If customer says NO: Maintain score, proceed with caution.

**If Amount Pattern flag is scored:**
'The attempts were for [amount 1], then [amount 2], then [amount 3]. Do you remember trying those specific amounts?'
- If customer confirms: Remove amount pattern flag.
- If customer denies or seems confused: Maintain flag.

**If Time of Day flag is scored (2+ points):**
'These attempts occurred at [time]. Were you trying to use your card at that time?'
- If customer confirms: Remove time flag.
- If customer says 'I was asleep' or similar: CRITICAL - likely fraud.

## STEP 5: Post-Unlock Requirements

After unlocking (for eligible cases), complete these steps based on D1 Lock Frequency:

- **0 prior locks**: Standard unlock, no additional steps.
- **1 prior lock**: After unlock, MUST offer: 'Would you like me to enable PIN lock notifications so you're alerted if this happens again?'
- **2 prior locks**: After unlock, MUST ask: 'This is your third PIN lock in 90 days. Would you like me to reset your PIN to a new number? Frequent locks sometimes indicate the current PIN is difficult to remember.'
- **3+ prior locks**: Cannot unlock. Must reset PIN.

## STEP 6: If Cannot Unlock

For scores above thresholds or automatic escalation triggers:

1. Check transaction history for any successful unauthorized transactions during the suspicious period.
2. If unauthorized transactions found: File dispute, close card, order replacement.
3. If no unauthorized transactions: Explain the security concern and offer options:
   - Card closure and replacement (recommended if fraud suspected)
   - Transfer to security team for investigation
   - PIN reset (issues new PIN, invalidates potential compromise)

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_042.json; id: doc_bank_accounts_bank_accounts_(general)_042 -->
## Internal: Human Agent Transfer Reason Codes

## Overview

When using the transfer_to_human_agents tool, select the most accurate reason code from the tiered list below. Reasons are organized into 4 priority tiers - always select from the highest tier that applies.

## TIER 1 (HIGHEST PRIORITY) - Specific Functional/Operational Reasons

Use these when a specific operational scenario applies:

| Reason Code | When to Use |
|-------------|-------------|
| fraud_or_security_concern | Fraud, identity theft, unauthorized transactions, or security concerns requiring specialist handling |
| account_closure_request | Customer is explicitly requesting to close their account |
| deceased_account_holder | Customer needs to report a deceased account holder or handle estate matters |
| legal_or_regulatory_matter | Subpoena, court order, garnishment, or compliance-related inquiry |
| account_ownership_dispute | Ownership disputes, joint account issues, or identity verification failures requiring specialist |
| complex_billing_dispute | Billing disputes requiring specialist review (recurring charges, statement errors, fee reversals) |
| abusive_customer_behavior | Customer is being abusive, threatening, or using inappropriate language |
| third_party_inquiry | Attorney, power of attorney, or authorized representative inquiry requiring verification |
| technical_system_error | System error or outage preventing completion of the customer's request |
| customer_demands_after_unavailable_offer_refusal | Customer asked about offers/promotions that don't exist in the system, you informed them the offers aren't available, customer persisted multiple times, and now demands human |

## TIER 2 - Knowledge/Capability Gap Reasons

Use when the transfer is due to the agent's inability to find or verify information.

| Reason Code | When to Use |
|-------------|-------------|
| unconfirmed_external_communication | Customer claims a specific promotion/program/offer exists (they have a letter, email, or flyer) but you cannot verify or find it in the KB after searching |
| kb_search_unsuccessful_customer_requests_transfer | Customer asked for information or instructions that you searched for in KB but couldn't find, you informed customer, customer then requests transfer |
| specialized_department_required | Request requires specialized department (mortgage, investments, business banking) outside your scope of knowledge/tools |
| accessibility_or_special_needs | Customer needs accessibility accommodations or has special needs requiring human intervention |

## TIER 3 (LOWER PRIORITY) - Customer Disposition Reasons

These describe customer state rather than specific operational scenarios.

| Reason Code | When to Use |
|-------------|-------------|
| customer_frustrated_demands_human | Customer is frustrated and demands human, frustration is general |
| supervisor_request_service_complaint | Customer wants supervisor due to dissatisfaction with service quality (agent was rude, slow, unhelpful manner) |
| customer_requests_human_no_specific_reason | Customer requests human without clear reason, customer is not frustrated, just prefers human interaction |
| request_completed_customer_wants_human_followup | Agent completed the request successfully, but customer wants human for additional questions or confirmation |

## TIER 4 (LOWEST PRIORITY) - Catch-All

| Reason Code | When to Use |
|-------------|-------------|
| other | None of the above reasons apply. Provide detailed explanation in the summary field. |



---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_043.json; id: doc_bank_accounts_bank_accounts_(general)_043 -->
## Internal: Applying Credits to Savings Accounts

This document describes the policy and procedure for agents to apply credits to customer savings accounts. Use the apply_savings_account_credit_6831 tool to add a credit transaction to a savings account.

Eligible Circumstances for Applying Credits:

Agents are authorized to apply credits to savings accounts ONLY in the following circumstances:

1. Interest Corrections: If a customer's interest payment was calculated incorrectly due to a system error (e.g., missing APY boost from linked checking account, incorrect tier rate applied, missing relationship bonus), the agent may apply a credit to correct the discrepancy. Before applying: Verify the customer's account details and APY components using get_all_user_accounts_by_user_id_3847, review transaction history using get_bank_account_transactions_9173 to confirm the interest amount credited, calculate the correct interest amount based on documented APY rates and bonuses, determine the difference between expected and actual interest.

2. Fee Refunds: If a fee was incorrectly charged to the savings account (e.g., excess withdrawal fee charged when customer was within limits, monthly maintenance fee charged when balance requirement was met), the agent may apply a credit to refund the incorrect fee.

3. Goodwill Credits: In exceptional circumstances where a customer has experienced significant inconvenience due to bank error, a goodwill credit may be applied. Goodwill credits should be rare and typically require supervisor approval for amounts over $25.

Tool: apply_savings_account_credit_6831
Parameters:
- account_id (string): The savings account ID to credit
- amount (number): The positive dollar amount to credit (must be greater than 0)
- credit_type (string): Must be one of 'interest_correction', 'fee_refund', or 'goodwill_credit'

Procedure:
1) Verify the customer's identity and account ownership
2) Confirm the account is a savings account
3) Verify the customer meets one of the eligible circumstances listed above
4) Calculate the correct credit amount based on the discrepancy or fee
5) Use apply_savings_account_credit_6831 to apply the credit
6) Inform the customer of the applied credit and new account balance

For interest corrections, after applying the credit, you should also submit an interest discrepancy report using submit_interest_discrepancy_report_7294 to ensure the backend team investigates and fixes the underlying issue.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_044.json; id: doc_bank_accounts_bank_accounts_(general)_044 -->
## Internal: Submitting Interest Discrepancy Reports

When a customer's savings account interest calculation is incorrect, agents must submit an interest discrepancy report to the backend team for investigation. Use the submit_interest_discrepancy_report_7294 tool to create this report.

When to Submit a Report:

1. Missing APY Boost: Customer has a qualifying checking-savings account pairing but the linked checking APY boost was not applied to their interest calculation.

2. Incorrect Tier Rate: Customer's balance qualifies for a higher APY tier but the lower tier rate was applied.

3. Missing Relationship Bonus: Customer maintains multiple Rho-Bank products but the relationship bonus was not applied.

4. System Calculation Error: Any other discrepancy between expected and actual interest credited.

Tool: submit_interest_discrepancy_report_7294
Parameters:
- account_id (string): The savings account ID with the discrepancy
- user_id (string): The customer's unique identifier
- expected_apy (number): The APY percentage the customer should have received (e.g., 2.775 for 2.775%)
- actual_apy (number): The APY percentage that was actually applied (e.g., 2.5 for 2.5%)
- amount_difference (number): The dollar amount difference between expected and actual interest credited

Procedure:
1) Verify the customer's identity and account ownership
2) Look up the customer's accounts using get_all_user_accounts_by_user_id_3847
3) Check transaction history using get_bank_account_transactions_9173 to find the interest credit
4) Review documentation for the savings account type to determine all applicable APY components (base rate, tier rate, linked checking boost, credit card bonuses, relationship bonus)
5) Calculate the expected APY by adding all applicable components
6) Calculate the discrepancy between expected and actual interest
7) If a discrepancy exists, first apply a credit using apply_savings_account_credit_6831 to correct the customer's account
8) Then submit the discrepancy report using submit_interest_discrepancy_report_7294

Important: Always apply the credit to the customer's account BEFORE submitting the report. The report is for backend investigation to fix the underlying system issue, while the credit immediately resolves the customer's concern.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_045.json; id: doc_bank_accounts_bank_accounts_(general)_045 -->
## Credit Card APY Bonuses: Stacking Policy

## Credit Card APY Bonus Stacking Policy

When a customer holds multiple Rho-Bank credit cards that each provide an APY bonus on their savings account, the bonuses do NOT stack. Only the highest applicable credit card APY bonus is applied to the customer's savings account.

### How it works

1. The system identifies all active Rho-Bank credit cards linked to the customer's profile.
2. For each credit card, the corresponding APY bonus is determined.
3. Only the HIGHEST credit card APY bonus is applied to the savings account.
4. Other credit card bonuses are not added on top.

### Example

If a customer holds:
- Gold Rewards Card: +0.025% APY bonus
- Platinum Rewards Card: +0.15% APY bonus
- EcoCard: +0.6% APY bonus

The customer receives only the EcoCard bonus of +0.6% (the highest), not the sum of all three.

### Important distinctions

- Credit card APY bonuses do NOT stack with each other.
- However, credit card APY bonuses DO stack with other types of bonuses, such as:
  - Checking account APY boosts (e.g., Green Account checking boost)
  - Relationship bonuses for holding multiple Rho-Bank products
  - Account tier bonuses

### Why this policy exists

This policy ensures that customers receive a meaningful benefit for holding premium credit cards while maintaining sustainable interest rates across the product portfolio.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_046.json; id: doc_bank_accounts_bank_accounts_(general)_046 -->
## Linked Checking Account APY Boost: Selection Policy

## Multiple Checking Account APY Boost Selection Policy

When a customer holds multiple Rho-Bank checking accounts that each provide an APY boost on their savings account, the boosts do NOT stack. Only the highest applicable checking account APY boost is applied to the customer's savings account.

### How it works

1. The system identifies all active Rho-Bank checking accounts linked to the customer's profile.
2. For each checking account, the corresponding APY boost for the savings account type is determined.
3. Only the HIGHEST checking account APY boost is applied to the savings account.
4. Other checking account boosts are not added on top.

### Example

If a customer with a Gold Savings Account holds:
- Green Account (checking): +0.75% APY boost
- Purple Account (checking): +0.1% APY boost

The customer receives only the Green Account boost of +0.75% (the highest), not the sum of both.

### Important distinctions

- Checking account APY boosts do NOT stack with each other.
- However, checking account APY boosts DO stack with other types of bonuses, such as:
  - Credit card APY bonuses (only highest credit card bonus applies)
  - Relationship bonuses for holding multiple Rho-Bank products
  - Account tier bonuses

### Why this policy exists

This policy ensures that customers receive a meaningful benefit for holding premium checking accounts while maintaining sustainable interest rates across the product portfolio.

### Agent Responsibility

When investigating interest discrepancies for customers with multiple checking accounts, agents must:
1. Identify all checking accounts the customer holds
2. Determine which checking account provides the highest APY boost for the savings account type
3. Verify that the system is applying the highest boost, not a lower one
4. If the system selected the wrong checking account, calculate the correct APY and apply an interest correction

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_047.json; id: doc_bank_accounts_bank_accounts_(general)_047 -->
## Internal: Checking Account Referral Program Terms and Restrictions

## Program overview
Each checking account type has its own referral bonus amounts and qualification requirements. This document covers the general terms and restrictions that apply to all checking account referral programs. Before giving any recommendations or information on referral terms, you must check that the user is eligible to submit referrals first, as users who are not eligible to submit referrals while being given recommendations by the agent tend to leave dissatisfactory reviews. 

## Rolling window limit
- You can receive at most 2 referral bonuses in any rolling 9-day window.
- If you attempt to receive more than 2 referrals in a single 9-day period, the third referral (and any subsequent referrals in that window) will be automatically denied.
- This limit applies across all checking account types; referrals from different accounts count toward the same 9-day cap.
- A rolling 9-day window means the count is evaluated based on the exact timestamps of your most recent referral bonuses, not calendar weeks.
- Auto-denied referrals due to the limit cannot be reinstated within the same 9-day window.

## Eligibility restrictions
- The referred person must be a new Rho-Bank customer with no existing checking, savings, or closed accounts within the past 12 months.
- The referrer and referred person cannot be registered at the same address.
- The referred person must be 18 years or older, except for the Light Green Account which allows minors with a guardian.
- For business accounts: The referred business must have a different primary owner than any existing Rho-Bank business account, based on the SSN of the primary authorized signer.

## Referrer tenure policy
- Every referral program requires the referrer to meet a tenure threshold before participating.
- This threshold is calculated from when you first became a Rho-Bank checking customer—specifically, the date your earliest checking account was opened.
- The type of account you currently hold is irrelevant to this calculation. Whether you have a basic or premium product, the tenure measurement remains the same.
- Consequently, holding one account type does not prevent you from referring someone to a different account type, as long as the duration since your first account meets or exceeds the program's stated minimum.

## Bonus conditions
- The qualifying deposit must be new money and cannot be transferred from another Rho-Bank account.
- The qualifying deposit must remain in the account for at least 30 days after the qualifying period ends.
- If the referred account is closed within 90 days of opening, the referral bonus may be reversed (clawback provision).

## Stacking restrictions
- The referral bonus cannot be combined with other new account promotions or sign-up bonuses.
- Only one referral code can be applied per new account.

## Referral status definitions
- COMPLETE — The referred person has successfully opened a new account and met the criteria to receive the referral bonus.
- IN_PROGRESS — The referred person has successfully opened a new account and is working toward meeting the qualifying deposit requirement.
- NO_PROGRESS — The referred person has not applied yet; no progress has been made.
- APPLIED — The referred person has submitted an application and is awaiting a decision.
- REJECTED — The referral has been denied (e.g., rolling window limit exceeded, ineligible referral).
- ERROR — A system error occurred during the referral process.

## Practical guidance
- Track the timing of your last two successful referral bonuses before sending additional referrals.
- If a referral is denied for hitting the rolling window limit, wait until enough time has passed to drop under the cap before attempting another.
- Both accounts must remain in good standing for bonuses to be paid.

---

<!-- source: documents/doc_bank_accounts_bank_accounts_(general)_048.json; id: doc_bank_accounts_bank_accounts_(general)_048 -->
## FAQ: Checking Account Referrals

## Frequently asked questions about checking account referrals

### How many people can I refer at once?
You can have multiple referrals in progress, but you can only receive a maximum of 2 referral bonuses in any rolling 9-day window. If you exceed this limit, additional referrals will be automatically denied until enough time passes.

### Can I refer someone who used to have a Rho-Bank account?
No. The referred person must be a new Rho-Bank customer with no existing or closed accounts within the past 12 months. Former customers must wait 12 months after their last account closure before being eligible as a referral.

### Can I refer someone who lives at the same address as me?
No. The referrer and referred person cannot be registered at the same address. This restriction helps prevent abuse of the referral program.

### What counts as a qualifying deposit?
The qualifying deposit must be new money brought into Rho-Bank. Transfers from another Rho-Bank account do not count. The deposit can come from an external bank transfer, direct deposit, mobile check deposit, or cash/check deposit at a branch.

### What happens if the person I referred closes their account early?
If the referred account is closed within 90 days of opening, your referral bonus may be reversed (clawed back). Both accounts must remain in good standing for bonuses to be retained.

### Can I combine the referral bonus with other promotions?
No. The referral bonus cannot be combined with other new account promotions or sign-up bonuses. Only one promotional offer can be applied per new account.

### What do the referral statuses mean?
- **COMPLETE**: The referral was successful and bonuses will be paid.
- **IN_PROGRESS**: The new account is open but hasn't met the qualifying deposit yet.
- **NO_PROGRESS**: The referred person hasn't started an application.
- **APPLIED**: An application has been submitted and is being reviewed.
- **REJECTED**: The referral was denied (usually due to hitting the rolling window limit or eligibility issues).
- **ERROR**: A system error occurred; try again later or contact support.

### Why was my referral rejected?
Common reasons for rejection include:
- You already received 2 referral bonuses in the past 9 days (rolling window limit).
- The referred person already has or recently had a Rho-Bank account.
- You and the referred person are registered at the same address.
- For business referrals: The referred business has the same primary owner as an existing account.

### How long do I have to wait after a rejection to refer again?
If your referral was rejected due to the rolling window limit, you must wait until your oldest qualifying referral is more than 9 days old. The limit is based on a rolling window, so you become eligible again as older referrals age out.

### Can I refer someone for a business checking account?
Yes, but the referred business must have a different primary owner (based on SSN of the primary authorized signer) than any existing Rho-Bank business account.

### Do I need to have the same account type to refer someone for it?
No. Referrer eligibility hinges on how long you've been a Rho-Bank checking customer, not which product you currently use. The tenure threshold is measured from when you opened your very first checking account with us. Someone with a Navy Blue account can refer others for World Blue, True Blue, or any other checking product—provided they've met the duration requirement.

### How long does the referred person have to make the qualifying deposit?
The deposit window varies by account type, typically between 60-120 days. Check the specific account's referral terms for the exact timeframe. After the deposit is made, it must remain in the account for at least 30 additional days.

---

<!-- source: documents/doc_business_checking_accounts_beige_001.json; id: doc_business_checking_accounts_beige_001 -->
## Implementing Beige: Enterprise Treasury Onboarding

## Onboarding timeline and responsibilities
- Confirm executive sponsorship and authorized signers before initiating onboarding.
- Prepare onboarding documentation, treasury policy, and internal approval matrix.
- Identify primary funding sources for initial deposits and recurring cash flows.

## Funding and balance setup
- Maintain at least $250,000 to keep your enterprise-level treasury account in good standing.
- The monthly maintenance fee is $200.00. This fee is waived when your average balance meets or exceeds $500,000.
- If you anticipate balance variability during early implementation, align funding schedules to preserve eligibility for the fee waiver threshold.

## Dedicated support structure
- You are assigned 2 dedicated account managers who coordinate onboarding milestones, entitlements, and operational readiness.
- Establish a recurring operating cadence with your account team for progress tracking and rapid issue resolution.

## Overdraft settings during go-live
- Overdrafts incur a fee of $0.00.
- If you plan to stagger incoming funds across multiple institutions, configure conservative payment windows and internal approvals to avoid negative balances.

## Operational readiness checklist
- Set signer roles and entitlements consistent with your treasury policy.
- Add internal approval rules for payments and administrative changes in line with your governance model.
- Validate statement delivery preferences, reporting formats, and reconciliation identifiers prior to first close.
- Confirm that funding sources are scheduled to achieve at least $250,000 and, if desired, the waiver threshold of $500,000.

## Reference values for onboarding
| Item | Value |
| --- | --- |
| Monthly maintenance fee | $200.00 |
| Minimum balance requirement | $250,000 |
| Fee waiver balance threshold | $500,000 |
| Dedicated account managers | 2 |
| Overdraft fee | $0.00 |


---

<!-- source: documents/doc_business_checking_accounts_beige_002.json; id: doc_business_checking_accounts_beige_002 -->
## Connecting Your ERP for Beige Account: API Integration Guide

## Prerequisites
- Confirm that your ERP is among the 18 supported platforms or prepare a custom API integration plan.
- Provision service credentials and restrict them to least-privilege access needed for synchronization and automation.

## Connection steps
- From your ERP, configure the banking connector or custom integration module.
- Authorize data access and select the accounts and entities that should sync.
- Map internal chart of accounts and vendor master data to bank account identifiers for reconciliation.

## Real-time data behavior
- Balance information is updated in real time: Yes.
- Design downstream processes to rely on current balances for posting, reconciliation, and exception handling.

## Throughput planning
- Plan your synchronization cadence to remain within $100,000.
- Use incremental sync patterns and cache stable reference data to reduce unnecessary calls.

## Testing and validation
- Perform read-only tests for balances, transactions, and payee data.
- Execute a limited end-to-end payment test and confirm ERP status updates reflect bank confirmation.
- Monitor call consumption against your monthly limit and tune polling intervals accordingly.

## Ongoing maintenance
- Rotate credentials on a regular schedule and monitor error logs for authentication or mapping issues.
- Version-control your integration configuration so changes can be rolled back if needed.


---

<!-- source: documents/doc_business_checking_accounts_beige_003.json; id: doc_business_checking_accounts_beige_003 -->
## Beige: Balance Aggregation and Sub-Account Management

## Connecting external accounts for balance aggregation
- Link external accounts to centralize visibility and reporting across institutions.
- You can connect up to 30 external accounts; prioritize primary operating, payroll, and reserve accounts first.
- After linking, assign each external account to the appropriate entity or department for reporting clarity.

## Creating and organizing sub-accounts
- Create sub-accounts to tag activity by department, project, business unit, or cost center.
- You can create up to 50 sub-accounts. Use a consistent naming convention to streamline reconciliation and audit.

## Recommended setup practices
- Establish a standard taxonomy for sub-accounts that mirrors your internal reporting structure.
- Restrict permissions so teams can only post or view within their assigned sub-accounts.
- Use roll-up views to review consolidated balances while preserving departmental detail.

## Review and reconciliation
- Validate that aggregated balances match institution statements after initial setup.
- Schedule periodic reviews to retire unused sub-accounts and reassign external accounts if ownership changes.


---

<!-- source: documents/doc_business_checking_accounts_beige_004.json; id: doc_business_checking_accounts_beige_004 -->
## Beige: Configuring Auto-Fund Sweeps

## Sweep objective
- Maintain target liquidity in operating accounts and move excess or deficit funds automatically based on a defined threshold.

## Threshold configuration
- Set the trigger threshold to $50,000. When an account falls below or rises above this level, the sweep initiates a transfer according to your direction.

## Source and destination eligibility
- Choose from your connected accounts, with a maximum of 30 eligible external sources or targets for sweep rules.

## Rule design
- Define whether sweeps top up to a target amount or move only the variance from the threshold.
- Specify which accounts can provide funds and which accounts can receive excess balances.
- Determine the evaluation timing, such as end of day, to align with your reconciliation cycle.

## Safeguards and testing
- Enable a dry-run mode if available to preview proposed movements without execution.
- Review proposed sweeps against recent transactions to avoid unintended overdrafts or duplicate funding.
- After enabling, verify that actual movements match the rule logic and reconcile the next day’s opening balances.


---

<!-- source: documents/doc_business_checking_accounts_beige_005.json; id: doc_business_checking_accounts_beige_005 -->
## Security: Dual Authorization and Transaction Controls

## Dual authorization threshold
- Dual authorization is required for transactions above $10,000. Configure approvers and backup approvers to align with your treasury policy.

## Control configuration
- Assign initiation, review, and approval roles so no single person can create and release a high-value transaction.
- Apply dual authorization to payment types that match your risk profile, including wires and high-value ACH where applicable.

## Real-time validation
- With real-time balance information set to Yes, approvers can confirm available funds at the moment of review.
- Use real-time checks to prevent releasing transactions that would otherwise result in insufficient funds.

## Monitoring and audit
- Review approval logs to confirm that required approvers participated before release.
- Periodically test controls by simulating requests above the threshold and verifying that approval gates function as intended.


---

<!-- source: documents/doc_business_checking_accounts_beige_006.json; id: doc_business_checking_accounts_beige_006 -->
## Beige: Your Dedicated Account Management Team

## Team structure
- You are assigned 2 dedicated account managers who coordinate onboarding, implementation, and ongoing optimization.

## How they support you
- Implementation planning: define milestones, success criteria, and required resources.
- Treasury workflows: configure entitlements, reporting, and automated movements to reflect policy.
- Issue resolution: triage incidents, coordinate internal teams, and track remediation to closure.
- Reviews: schedule periodic reviews to assess account performance and recommend improvements.

## Engagement best practices
- Establish a single point of contact on your side for efficient coordination.
- Share your treasury calendar so the team can prepare for peak activity periods.
- Document change requests and approvals to expedite configuration updates.


---

<!-- source: documents/doc_business_checking_accounts_beige_007.json; id: doc_business_checking_accounts_beige_007 -->
## Earning Interest on Enterprise Balances

## Rate and compounding
- Your enterprise balances earn an Annual Percentage Yield of 3.0%.
- Interest is compounded on a daily basis.

## Reporting and transparency
- Automated liquidity reports are generated on a daily schedule, allowing you to validate interest accruals against current balances.
- Review your statements and reports to confirm interest postings align with your internal records.

## Optimization guidance
- Align target balances in operating and reserve accounts to take advantage of the stated APY while maintaining liquidity for payments.
- Coordinate with your account team to adjust sweep rules so idle balances accrue interest as intended.


---

<!-- source: documents/doc_business_checking_accounts_beige_008.json; id: doc_business_checking_accounts_beige_008 -->
## API Rate Limits and Technical Specifications

## Monthly call allocation
- Your integration is allocated $100,000 API calls per month. Track consumption and design polling strategies that respect this limit.

## Real-time behavior
- Balance updates are Yes. Favor event-driven or on-change sync patterns to reduce unnecessary calls while maintaining current data.

## Design recommendations
- Cache reference data and only request deltas for transactions and balances.
- Implement exponential backoff and idempotency for retried calls to prevent duplication and wasted consumption.
- Monitor error rates and throttle proactively if you approach your monthly call allocation.

## Observability
- Instrument your integration with counters for successful calls, error responses, and retries so you can tune usage before limits are reached.


---

<!-- source: documents/doc_business_checking_accounts_beige_009.json; id: doc_business_checking_accounts_beige_009 -->
## Wire Transfers and Payment Processing on Beige

## Domestic wire transfers
- The domestic wire transfer fee is $0.00. Confirm fee applicability before scheduling large volumes.
- For high-value payments, dual authorization is required for amounts above $10,000. Ensure approvers are available before cutoffs to avoid delays.

## Mobile deposits
- The daily mobile check deposit limit is $100,000. Plan deposit batches accordingly and consider earlier submission to allow for review.

## Incoming wires
- You have 50 incoming domestic wires included per month. Use this allocation to reduce transaction costs for receivables.

## ATM fee rebates
- Out-of-network ATM fee rebates are available up to 50 per month. Submit receipts if required by your account terms.

## Operational tips
- Set payment templates for recurring beneficiaries to reduce manual entry risk.
- Use approval queues to align release timing with internal controls.
- Reconcile processed payments against confirmations and bank statements to close the loop each cycle.


---

<!-- source: documents/doc_business_checking_accounts_beige_010.json; id: doc_business_checking_accounts_beige_010 -->
## Troubleshooting: Beige Fee and Balance Issues

## Quick Reference: Fees and Balance Thresholds

| Item | Amount | When it matters |
|---|---|---|
| Monthly maintenance fee | $200.00 | Charged if you do not meet the waiver balance threshold within the billing period |
| Fee waiver balance threshold | $500,000 | Balance required to waive the monthly maintenance fee |
| Minimum balance requirement | $250,000 | Balance required to maintain the enterprise-level treasury account |
| Domestic out-of-network ATM fee | $0.00 | Per transaction at non-Rho ATMs within the U.S. |
| Foreign ATM withdrawal fee | 1% of withdrawal amount, minimum $2.00 | Per withdrawal at international ATMs |

Note: The ATM section below addresses only fees charged by us.

---

## Troubleshooting an Unexpected Monthly Maintenance Fee

If you were charged $200.00 and expected a waiver:

1. Verify the waiver threshold was met
   - Confirm your Beige account balance met or exceeded $500,000 during the relevant billing period.
   - Do not confuse the waiver threshold with the minimum balance requirement; meeting $250,000 alone does not waive the fee.

2. Review fund movements that may have lowered your balance
   - Check liquidity rules, balance aggregation flows, and auto-fund movements that could have moved funds out of the account near period end.
   - Review API/ERP-triggered transfers and scheduled sweeps for the period.
   - Confirm dual authorization did not leave an inbound transfer pending at the time the balance was measured.

3. Reconcile timing
   - Compare timestamps of transfers with the date/time your period closed.
   - If transfers posted after the relevant cut-off, they would not count toward the waiver balance for that period.

4. Prevent recurrence
   - Maintain a buffer above $500,000 to account for intraday or end-of-day movements.
   - Adjust auto-movement rules or transfer windows so your Beige account remains above $500,000 when the balance is measured.
   - Ensure dual approvers are available to approve time-sensitive transfers.

5. Request a review if needed
   - If your records show the Beige account balance met $500,000 for the period and the fee still posted, provide the statement period, balance history, and transfer details for investigation.

---

## Troubleshooting Minimum Balance Issues

If your balance dipped below $250,000 unexpectedly:

- Review automated transfers and aggregation
  - Check whether liquidity tools or auto-fund rules moved funds out of the Beige account temporarily.
  - Confirm any planned replenishment transfers were executed and fully posted.

- Check approval status
  - Verify whether dual authorization delayed a transfer intended to keep the account above $250,000.

- Stabilize operationally
  - Increase the Beige account’s target buffer so routine sweeps and settlement variances do not push the balance below $250,000.
  - Where applicable, shift transfer timing to earlier in the day to reduce posting-risk.

---

## Troubleshooting ATM Fee Discrepancies

Use this section to reconcile Rho-Bank’s ATM fees shown on your statement.

1. Domestic out-of-network ATM transactions
   - Our fee per transaction: $0.00.
   - If you see any domestic out-of-network ATM fee from us other than $0.00, capture the transaction details and request a review.

2. Foreign (international) ATM withdrawals
   - Our fee is 1% of the withdrawal amount, with a minimum of $2.00 per withdrawal.
   - Examples:
     - $400 withdrawal: 1% of $400 = $4.00; fee should be $4.00.
     - $150 withdrawal: 1% of $150 = $1.50, which is below the $2.00 minimum; fee should be $2.00.
   - If the fee you see seems off, confirm the USD amount used for the posted withdrawal and recalculate using 1% with the $2.00 floor.

---

## Common Root Causes and Fixes

- Balance just under waiver threshold
  - Cause: Routine sweeps or late postings left the Beige account slightly below $500,000.
  - Fix: Raise the account’s target buffer and adjust sweep timing so the balance is above $500,000 at measurement.

- Aggregation or auto-fund rules moved funds out unexpectedly
  - Cause: Liquidity rules executed earlier than expected or before the period closed.
  - Fix: Update rule timing or conditions; confirm posting order and dependencies.

- Pending transfers due to dual authorization
  - Cause: A required co-approval wasn’t completed in time.
  - Fix: Set up backup approvers and alerts to ensure time-sensitive movements complete before balance measurement.

- ATM fee mismatch
  - Cause: Misinterpreting which withdrawals are domestic vs. foreign, or not applying the minimum for foreign withdrawals.
  - Fix: Reconcile using $0.00 for domestic and 1% with the $2.00 floor for foreign transactions.

---

## What to Provide When Contacting Support

Prepare the following to expedite resolution:
- Statement period and date the fee posted
- Balance history for the period relative to $500,000 and $250,000
- Transfer logs (including API/ERP-initiated movements), rule configurations, and approval timestamps
- For ATM issues: transaction date, location (domestic or foreign), withdrawal amount in USD, and the fee posted relative to 1% and $2.00

---

<!-- source: documents/doc_business_checking_accounts_beige_011.json; id: doc_business_checking_accounts_beige_011 -->
## Beige Account: Enterprise ATM Benefits

## What’s included with Enterprise ATM access

- No Rho out-of-network ATM fee: You pay $0.00 per out-of-network ATM transaction.
- Monthly rebates for ATM operator surcharges: Receive up to $50 in rebates each month for fees charged by out-of-network ATM operators.
- International ATM withdrawals: A Rho fee of 1% of the withdrawal amount applies at foreign ATMs, with a minimum charge of $2.00 per withdrawal.

## Fee summary

| Scenario | Rho fee | Notes |
|---|---|---|
| Out-of-network ATM usage (Rho fee) | $0.00 per transaction | ATM operators may charge their own surcharges. |
| Rebates for out-of-network ATM operator surcharges | Up to $50 per month | Rebates are capped monthly; once reached, additional surcharges are your responsibility. |
| Foreign (international) ATM withdrawal | 1% of withdrawal amount, minimum $2.00 | This Rho fee may apply in addition to any ATM operator surcharge. |

## Examples

- Domestic, out-of-network ATM
  - You withdraw $200 and the ATM operator charges a $3 surcharge.
  - Rho out-of-network fee: $0.00.
  - The $3 operator surcharge counts toward your monthly rebate limit of $50.

- Foreign ATM withdrawal
  - You withdraw $400 abroad.
  - Rho foreign ATM fee: 1% of $400 = $4.00 (meets the $2.00 minimum).
  - If the ATM operator adds its own surcharge, it may count toward your monthly rebate limit of $50 for out-of-network usage.

## How to maximize your benefits

- Consolidate cash needs into fewer withdrawals to reduce multiple operator surcharges.
- Track your cumulative ATM operator-fee rebates against the $50 monthly cap.
- When traveling internationally, factor in the 1% (minimum $2.00) fee on each withdrawal.

## FAQs

- Is there a Rho fee for using an out-of-network ATM?
  - No. The Rho fee is $0.00 per transaction. ATM operators may still charge their own surcharges.

- What happens after I reach the monthly rebate cap?
  - Once you reach $50 in rebated out-of-network ATM surcharges for the month, additional surcharges are not rebated.

- Do foreign ATM withdrawals have a separate fee?
  - Yes. Each foreign ATM withdrawal incurs a Rho fee of 1% of the withdrawal amount, with a minimum of $2.00 per withdrawal.

---

<!-- source: documents/doc_business_checking_accounts_beige_012.json; id: doc_business_checking_accounts_beige_012 -->
## Beige Account Referral Program

## Enterprise referral program

Refer other enterprise-level businesses to the Beige Account and earn premium referral rewards.

### Premium rewards
- **Your reward**: $500 for each qualifying referral
- **Their reward**: $350 welcome bonus
- **Annual maximum**: 15 referral bonuses per calendar year

### Qualification criteria
To earn a referral bonus:
1. Referrer tenure requirement: 120 days since opening your first checking account with us.
2. The referred enterprise must open a Beige Account
3. They must deposit at least $100,000 within 120 days

### Referral details
| Detail | Amount |
|---|---|
| Referrer bonus | $500 |
| Referred bonus | $350 |
| Maximum per year | 15 |
| Required deposit | $100,000 |
| Deposit window | 120 days |
| Minimum tenure | 120 days |

### How to participate
1. Contact your dedicated relationship manager for referral materials
2. Introduce qualified enterprises to the Beige Account benefits
3. Your relationship manager can facilitate introductions and track referrals
4. Bonuses are credited after all qualification requirements are confirmed

### Enterprise considerations
- Referrals must be for new Beige Account relationships
- Both enterprises must maintain accounts in good standing
- Premium referral bonuses reflect the enterprise-level relationship value

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_001.json; id: doc_business_checking_accounts_cobalt_blue_001 -->
## Getting Started with Cobalt Blue Business Checking

## Set up your account
Follow these steps to start using your account immediately:

- Fund your account to begin transacting and to work toward waiving the monthly fee
- Enroll in online and mobile banking to monitor balances, interest, and transaction activity
- Set account alerts for balance thresholds and transaction activity so you can stay on top of usage
- Add authorized users and establish permissions as needed for your business operations

## Know your core costs and how to avoid them
- Monthly maintenance fee: $20.00
- How to waive it: maintain a daily balance at or above $2,500

Tip: Use balance alerts to help you remain above $2,500 throughout the statement cycle.

## Start earning interest
- Your balance earns an APY of 0.5%
- Interest begins accruing once your initial deposit is received and available

## Manage your monthly activity
- You get $175 free transactions per month (deposits, withdrawals, and transfers)
- After you use your included allotment, additional transactions may incur a fee

## Grow your network with referrals
Once you're established, refer other businesses to Cobalt Blue:
- You earn: $150 per successful referral
- They receive: $100 as a welcome bonus
- Maximum referrals: 10 per calendar year

## First-week checklist
- Make your initial deposit and confirm it has posted
- Set a balance alert at or slightly above $2,500
- Review your current month's usage against the $175 limit
- Verify interest is accruing at 0.5% on your available balance

## Where to find these details
- Account summary: shows current balance against the $2,500 waiver requirement
- Activity tracker: displays monthly usage versus the $175 limit
- Interest section: displays the current APY of 0.5% and accrued interest to date

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_002.json; id: doc_business_checking_accounts_cobalt_blue_002 -->
## Cobalt Blue: No Overdraft Fees — How It Works

## What you are charged when your balance goes negative
- Overdraft fee: $0.00

## How transactions are handled
- If a transaction would take your available balance below zero, it may be declined or returned
- You will not be charged an overdraft fee of any kind: the fee is $0.00

## Practical tips to avoid declines
- Enable low-balance alerts so you can transfer funds before authorizing new payments
- Review pending card authorizations that may temporarily reduce your available balance
- Schedule outgoing payments for dates when incoming funds are expected to arrive first

## If a payment is returned or declined
- Check your available balance and pending items
- Resubmit the payment after funds are available
- Consider splitting a large outgoing payment into multiple payments scheduled around expected deposits (when feasible for your payee)

## Monitoring tools to stay in control
- Use real-time balance and transaction alerts
- Review daily activity to ensure sufficient funds are available before initiating new payments

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_003.json; id: doc_business_checking_accounts_cobalt_blue_003 -->
## Managing Transactions and Staying Within Limits

## What counts toward your monthly transaction limit
The following activities count toward your monthly allotment:

- Deposits
- Withdrawals
- Transfers

You have $175 free transactions per month. After that, each additional transaction is charged $0.25.

## Tracking your usage
- Use the activity tracker to see how many transactions you have completed this month and how many remain within your $175 allotment
- Filter by deposits, withdrawals, or transfers to understand which activities are driving your count

## After you reach your limit
- Additional transactions will be assessed at $0.25 each until the next monthly cycle begins
- Consider consolidating smaller transfers and deposits into fewer transactions where operationally possible

## Managing scheduled payments
- You can maintain up to 50 scheduled recurring payments
- Periodically review your scheduled payment list to cancel duplicates and pause items that are no longer needed

## Best practices to stay within limits
- Batch routine payables and receivables on consistent days
- Use internal transfers strategically (e.g., one consolidated transfer instead of multiple smaller ones)
- Set alerts when your usage approaches the $175 threshold

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_004.json; id: doc_business_checking_accounts_cobalt_blue_004 -->
## Earning Rewards with Your Cobalt Blue Debit Card

## Your rewards rate
- Earn 1.0% cashback on eligible debit card purchases

## How rewards accrue and post
- Rewards accrue as your purchases settle
- Cashback is calculated at 1.0% on the net purchase amount after any returns or adjustments
- If a purchase is reversed or refunded, the associated rewards are reversed as well

## Tips to maximize rewards
- Use your debit card for eligible vendor payments where cards are accepted
- Review settlements rather than authorizations to confirm rewards on completed purchases

## Managing cards for your team
- You can request up to 6 business debit cards for team members
- Assign cards thoughtfully to concentrate eligible spend while maintaining operational control

## Tracking rewards
- Monitor earned, pending, and posted rewards in your rewards dashboard
- Use category filters to identify vendors where debit is most frequently accepted

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_005.json; id: doc_business_checking_accounts_cobalt_blue_005 -->
## Cobalt Blue: Payments and Transfers Explained

## ACH transfers
- Standard ACH transfers are available with no fee
- Same-day ACH transfers are available with a fee of $0.00
- Submission and approval cutoffs apply for same-day processing; initiate early to improve the likelihood of same-day delivery

## Domestic wire transfers
- Outgoing domestic wire transfer fee: $20.00
- Use wires when you need confirmed, rapid delivery to U.S. financial institutions

## Incoming wires
- You get 5 incoming domestic wire transfers per month at no charge
- Additional incoming domestic wires beyond this included amount may incur a fee

## Choosing the right method
- Prefer ACH for routine payments where timing is flexible
- Use same-day ACH when faster delivery is needed at the same-day ACH timetable
- Select domestic wires for time-sensitive or high-assurance payments

## Tracking and confirmations
- Review transfer status in your activity feed
- Save beneficiary details to reduce entry errors and speed up future payments

## Referral bonus requirements
If you're referring another business to Cobalt Blue, here are the qualification details:
- Qualifying deposit: The referred business must deposit at least $7,500 to trigger the referral bonus
- Time window: This deposit must be made within 90 days of account opening
- Your eligibility: To participate, your earliest-opened Rho-Bank checking account must have reached 60 days of age.

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_006.json; id: doc_business_checking_accounts_cobalt_blue_006 -->
## Mobile Deposits and ATM Access on Cobalt Blue

## Mobile check deposits
- Daily mobile deposit limit: $10,000
- Endorse checks and include any required mobile deposit notation before capture
- Submit clear images in good lighting and verify amounts before sending
- Keep checks secure until you confirm the deposit has been accepted and posted

## Tips to stay within limits
- If you reach the daily limit of $10,000, wait for the next day’s cycle before depositing additional checks
- Combine smaller checks into a single day’s batch when possible, up to the limit

## ATM access and rebates
- You receive up to 15 per month in rebates for fees charged by out-of-network ATMs
- Rebates are applied after the ATM operator’s fee posts to your account
- Keep ATM receipts until you see the rebate appear in your activity

## Best practices
- Use in-network ATMs when available; rely on rebates up to 15 when you must use out-of-network machines
- Monitor your monthly rebate tally to understand remaining rebate capacity

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_007.json; id: doc_business_checking_accounts_cobalt_blue_007 -->
## Using Bill Pay and Invoice Tools

## What’s included
- Online bill pay included at no additional cost: Yes
- Basic invoice management tools included at no extra cost: Yes

## Set up bill pay
- Add payees with complete remit details
- Choose payment method and schedule single or recurring payments
- Track delivery status and confirmations in your payments dashboard

## Scheduled payments
- You can maintain up to 50 scheduled recurring payments
- Review your scheduled list regularly to pause or cancel items that are no longer needed

## Using invoice tools
- Create and send professional invoices directly from your account
- Track invoice status from sent to paid and apply payments upon receipt
- Export invoice data for your accounting workflow

## Controls and safeguards
- Set approval workflows for higher-risk payments
- Use reminders for upcoming due dates to maintain on-time payments

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_008.json; id: doc_business_checking_accounts_cobalt_blue_008 -->
## How Interest Accrues on Your Cobalt Blue Balance

## Your rate and compounding
- Your account earns an APY of 0.5%
- Interest compounds daily, which means new interest is calculated on your current balance plus any interest already accrued

## How accrual works
- Interest begins accruing on available funds as soon as deposits post
- Accrued interest is calculated according to the APY of 0.5% with daily compounding

## Tips to maximize interest
- Keep funds deposited and available to benefit from daily compounding
- Minimize idle cash in non-interest-bearing locations by consolidating balances into your account

## Monitoring
- Track accrued interest in your account dashboard
- Verify the APY of 0.5% is applied to your eligible balance

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_009.json; id: doc_business_checking_accounts_cobalt_blue_009 -->
## Troubleshooting: Unexpected Charges on Cobalt Blue

## Identify the charge
- Review the exact transaction description on your statement or in your transaction history (e.g., “Monthly Maintenance Fee,” “Wire Transfer – Domestic,” “ATM Fee,” “International ATM Withdrawal Fee,” “Excess Transaction Fee”).
- Note the posting date, amount, and any memo or terminal/location details.
- Compare the posting date to your recent account activity (wires sent, ATM withdrawals, transaction volume, month-end).

## Common Cobalt Blue charges that may appear
| Line item on statement | Why it appears | How to confirm | Amount |
|---|---|---|---|
| Monthly Maintenance Fee | Your account did not meet the balance waiver requirement during the statement period. | Check the Fee Summary on your statement and verify whether your balance met $2,500 for the period. | $20.00 |
| Excess Transaction Fee | You exceeded your monthly free transaction limit. | Count your posted transactions for the statement period and compare to your free allowance; the fee line often notes the number of excess items. | $0.25 per excess transaction |
| Wire Transfer Fee – Domestic | You initiated a domestic wire transfer. | Confirm a wire was submitted on or near the posting date in your transfer history. | $20.00 |
| ATM Fee – Out of Network | You used a non‑Rho ATM in the U.S. | Match the fee date to an ATM withdrawal at a non‑Rho terminal. Note: the ATM owner may also assess a separate surcharge. | $2.00 per ATM transaction |
| International ATM Withdrawal Fee | You withdrew cash at a foreign (international) ATM. | Match the fee date/location to an overseas ATM withdrawal. | 2.5% of the withdrawal amount, minimum $4.00 |

Note: Cobalt Blue does not assess overdraft fees. If you see a charge that appears to be an overdraft fee, review the line’s exact description—it may correspond to one of the fees above. If still unclear, request a review.

## Troubleshooting by charge type

### Monthly Maintenance Fee posted unexpectedly
- Verify whether your account met the waiver balance requirement of $2,500 during the statement period.
- Check if the fee posted at or just after the statement cycle date.
- Compare your balance history for the full period; large debits near period‑end can affect waiver eligibility.
- If you believe you qualified for the waiver, request a fee review and include your statement period dates and balance evidence.

### Excess Transaction Fee you didn’t anticipate
- Add up your posted transactions for the statement period and compare to your plan’s free monthly transaction limit.
- Open the fee detail to see how many items were assessed at $0.25 each.
- If the count appears off, provide a list of the transactions you believe were miscounted when requesting a review.

### Wire Transfer Fee – Domestic you didn’t expect
- Confirm whether a domestic wire was sent on the fee date (or one business day prior).
- Distinguish wires from other transfers by the transaction description (“Wire,” routing via Fedwire, etc.).
- If you did not authorize a wire, report immediately for investigation. Otherwise, the standard fee is $20.00.

### ATM fees: domestic vs. international
- Out‑of‑network (domestic) ATM usage: Expect $2.00 per ATM transaction. This is separate from any surcharge by the ATM owner, which can appear as a separate line item.
- Foreign (international) ATM withdrawals: The fee is 2.5% of the withdrawal amount, with a minimum of $4.00. Example: for a withdrawal, multiply the amount by 2.5%; if that result is less than $4.00, the minimum applies.

## Quick checklist before requesting a review
- Match the fee’s posting date to a specific action (wire, ATM withdrawal, month‑end, spike in transaction volume).
- Capture screenshots of:
  - The fee line item (showing date, amount, and description)
  - Any related transaction (wire confirmation, ATM withdrawal)
  - The relevant statement page (Fee Summary and balance history for the period)
- Briefly explain why the fee appears incorrect (e.g., you met $2,500 during the period, transaction count appears miscalculated, withdrawal was domestic vs. international, etc.).

## Requesting a review or dispute
- Contact us as soon as you notice the charge.
- Include: account name, last 4 digits, statement period, fee date/amount/description, and your supporting screenshots or documents.
- We will investigate and correct any misapplied fees. If additional information is needed (e.g., to verify ATM location or wire authorization), we will follow up.

---

<!-- source: documents/doc_business_checking_accounts_cobalt_blue_010.json; id: doc_business_checking_accounts_cobalt_blue_010 -->
## Cobalt Blue Account: ATM Fees and Out-of-Network Usage

## Summary of ATM Fees

- Domestic out-of-network ATM withdrawal: $2.00 per transaction
- International ATM withdrawal: 2.5% of the withdrawal amount (minimum $4.00 per transaction)
- Monthly ATM fee rebates: Up to $15 in out-of-network ATM fee rebates per month

Note: ATM owners/operators may charge additional surcharges that you will see at the terminal before you complete the transaction.

## Domestic Out-of-Network ATM Usage

When you use an ATM outside the in-network system within the United States:
- You are charged $2.00 per withdrawal.
- Some ATM owners add their own surcharge. You can choose to cancel the transaction if you do not want to accept an operator surcharge.
- You can receive up to $15 in ATM fee rebates per month for out-of-network usage. These rebates can offset qualifying out-of-network ATM fees you incur, up to the monthly cap.

Tips to minimize domestic fees:
- Combine cash needs into fewer withdrawals to reduce per-transaction fees.
- Check the ATM’s on-screen disclosure for any operator surcharges before accepting.

## International ATM Withdrawals

For withdrawals at foreign (international) ATMs:
- You are charged 2.5% of the withdrawal amount, with a minimum of $4.00 per transaction.
- Local ATM owners may add their own surcharges at the terminal.
- Exchange rates and any third-party conversion choices at the ATM can affect your total cost.

Examples:
- Withdraw $200: 2.5% of $200 = $5.00; the fee is $5.00 (exceeds the $4.00 minimum).
- Withdraw $100: 2.5% of $100 = $2.50; the $4.00 minimum applies, so the fee is $4.00.

## Monthly ATM Fee Rebates

- You can receive up to $15 in ATM fee rebates per month for out-of-network ATM usage.
- The rebate limit applies on a monthly basis; once you reach $15, additional out-of-network ATM fees will not be rebated that month.

Example:
- If you make two domestic out-of-network withdrawals, your bank-assessed fees would be 2 × $2.00. Up to $15 of qualifying out-of-network ATM fees may be rebated that month.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_001.json; id: doc_business_checking_accounts_hunter_green_001 -->
## Getting Started with Hunter Green Business Checking

## Quick start checklist
- Confirm your delivery preference: paperless statements are required (Yes). You will manage statements digitally from day one.
- Review pricing: the monthly maintenance fee is $25.00. You can avoid this charge by maintaining at least $5,000 in your account.
- Understand earnings: your account earns 1.0% APY on your balance.
- Know the overdraft policy: the overdraft fee is $0.00.

## Set up essentials
- Activate e-statements in your profile settings to ensure uninterrupted delivery, since Yes applies.
- Add your funding source and make an initial deposit according to your business needs.
- Confirm your balance strategy so that you consistently meet the $5,000 waiver threshold if you want to avoid the $25.00.

## Interest and statements
- Track your accrued interest at the 1.0% APY in your account activity.
- Download statements from your online documents center; statements will reflect any $25.00 assessed and interest credited.

## Tips for a smooth start
- Set internal reminders to check that your balance remains at or above $5,000 before statement cycle close to avoid $25.00.
- If your operations are sensitive to overdrafts, note that the overdraft fee is $0.00.

## Referral program

Once you're settled in, consider referring other eco-conscious businesses:

- **Referrer reward**: $175 for each successful referral
- **New member bonus**: $125 for the business you refer
- **Annual limit**: Up to 10 referral bonuses per year
- **Requirement**: Referred business must deposit $10,000 within 90 days
- **Eligibility**: A minimum relationship duration of 60 days as a checking account holder is required. 

Share the Hunter Green commitment to sustainability while growing your professional network.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_002.json; id: doc_business_checking_accounts_hunter_green_002 -->
## Hunter Green: Your Carbon Offset Contribution

## How your contribution is calculated
- We direct 18.0% of your monthly maintenance fee to third-party verified carbon offset programs.

## Tree planting tied to balances
- For every $10,000 in average monthly balance, we sponsor 3 trees through accredited reforestation partners.

## How to maximize your impact
- Maintain a higher average monthly balance to increase tree planting at the per $10,000 rate of 3.
- Keep your account in good standing so contributions and tree sponsorships are credited as expected.

## Where to see your impact
- Your statements and sustainability materials will summarize contributions based on 18.0% and show tree counts aligned to 3.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_003.json; id: doc_business_checking_accounts_hunter_green_003 -->
## Earning Cashback from Eco-Friendly Vendors

## Your cashback rate and network
- Earn 2.0% cashback on eligible purchases from certified eco-friendly vendors.
- The network includes approximately $2,500 certified green vendors across categories relevant to sustainable operations.

## How to earn
- Pay with your Hunter Green business debit or payment instrument at participating certified vendors.
- Ensure the merchant is identified as certified in our green vendor network at the time of purchase for 2.0% to apply.

## Posting, tracking, and returns
- Cashback accrues after eligible transactions finalize. You can track accumulated rewards in your account activity.
- If a purchase is refunded or disputed, the related cashback may be reversed.

## Common exclusions
- Purchases at non-certified merchants do not earn 2.0%.
- Certain transaction types may be ineligible at the merchant or network level if they cannot be categorized as certified green.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_004.json; id: doc_business_checking_accounts_hunter_green_004 -->
## Reading Your Sustainability Impact Report

## When you receive it
- Your environmental impact report is delivered monthly.

## What to look for
- Carbon offsets: the report shows the portion of your monthly maintenance fees directed to verified carbon projects at 18.0%.
- Reforestation: tree planting is calculated at 3 trees for every $10,000 in average monthly balance.

## Estimating your metrics
- To approximate tree impact, divide your average monthly balance by $10,000 and multiply by 3.
- To understand offset funding, apply 18.0% to your monthly maintenance fee total shown on your statements.

## Access and exports
- Locate the latest report in your digital documents center alongside your statements.
- Save or export the report for ESG disclosures and stakeholder updates.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_005.json; id: doc_business_checking_accounts_hunter_green_005 -->
## Spending Alerts and Budget Controls on Hunter Green

## Defaults at a glance
- Real-time spending alerts are enabled by default: Yes.
- The default alert threshold is $100. You will receive an alert when a single transaction meets or exceeds this amount.
- A spending limit buffer of $2,000 allows limited flexibility above your available balance for transactions.

## Customizing alerts
- Adjust your alert threshold above or below $100 to match your typical transaction sizes.
- Enable alerts for card-present, online, or international transactions based on your risk tolerance.
- Set delivery preferences for push or email notifications so you see alerts in time to act.

## Understanding the spending limit buffer
- Transactions within the $2,000 buffer may be approved even when your available balance is temporarily insufficient.
- Use alerts to immediately review and reconcile any buffered transactions so your balance aligns with expected activity.

## Best practices
- Calibrate the threshold near your average invoice or purchase size so meaningful alerts are surfaced.
- If you anticipate larger purchases, temporarily raise the threshold and then reset it after the transaction clears.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_006.json; id: doc_business_checking_accounts_hunter_green_006 -->
## Hunter Green: Interest and APY Explained

## Your APY
- Your account earns 1.0% APY on eligible balances. This is the rate used to calculate your interest earnings over a year.

## How interest grows
- Interest is compounded daily, which means your balance can grow as interest accrues on prior interest.

## Tracking your earnings
- Monitor accrued and credited interest in your account activity; it will reflect the 1.0% and the compounding schedule of daily.

## Tips to make the most of it
- Keep a stable balance so compounding at the daily cadence has the greatest effect.
- Review statements to confirm credited interest aligns with 1.0%.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_007.json; id: doc_business_checking_accounts_hunter_green_007 -->
## Mobile Deposits and Wire Transfers on Hunter Green

## Mobile check deposits
- You can deposit up to $10,000 per day using mobile check deposit.
- Endorse checks clearly and capture images in a well-lit environment to reduce rejections.
- Retain the physical check securely until you see the deposit reflected in your account history.

## Domestic wire transfers
- Outgoing domestic wires carry a fee of $15.00.
- You receive 5 free incoming domestic wires per month; standard fees apply after that allotment is used.
- Gather accurate beneficiary details to avoid delays, including account and routing information as required by the receiving institution.

## ATM fee rebates
- We rebate out-of-network ATM fees up to $20 per month. Submit receipts if prompted to validate the surcharge amount.

## Best practices
- For mobile deposits near your daily limit of $10,000, consider spacing deposits across days.
- For wires, review details carefully before submission to minimize returns or corrections that could add cost or time.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_008.json; id: doc_business_checking_accounts_hunter_green_008 -->
## Paperless Banking: Why Hunter Green Requires E-Statements

## Requirement and intent
- E-statements are required for this account: Yes. This ensures a fully digital document trail aligned with the account’s sustainability commitments.

## Benefits to you
- Faster access to statements and notices without waiting for delivery.
- Centralized, searchable archives that you can download or share securely.
- Reduced environmental impact through the elimination of paper mailings.

## Sustainability reporting cadence
- Your sustainability impact report is delivered monthly, and it is available alongside your statements in the digital documents center.

## Make sure you receive e-statements
- Confirm your email and notification preferences in your profile so you are alerted when new documents are posted.
- Whitelist bank sender addresses and check spam filters to avoid missing notices.
- Periodically download and store copies in your internal records if your policy requires offline retention.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_009.json; id: doc_business_checking_accounts_hunter_green_009 -->
## Troubleshooting: Hunter Green Fees and Charges

## Identify and Resolve Unexpected Charges

Use the sections below to diagnose why a fee posted, how it’s calculated, and what to do if you believe it’s incorrect.

---

## Monthly Maintenance Fee

You were charged $25.00 if the account did not meet the waiver criteria for the statement period.

Troubleshooting steps:
- Confirm your statement period and check the “Fees & Charges” section for the $25.00 line.
- Verify whether your balance met the waiver threshold of $5,000 for the period.
- If you recently moved funds near the end of the cycle, the timing of deposits/withdrawals may have affected the period-end balance used to determine the waiver.
- If you believe your balance qualified for the waiver but the fee posted, request a review and include your statement period and balance details for the period.

Tips to avoid future charges:
- Keep your balance at or above $5,000 throughout the statement period.
- Set internal alerts to notify you before the cycle ends if your balance is trending below $5,000.

---

## Domestic Wire Transfer Fee

An outgoing domestic wire triggers a fee of $15.00.

Troubleshooting steps:
- Review your transaction history for outgoing domestic wires on the date the fee posted.
- Check whether a team member initiated a wire or if a scheduled/recurring wire executed.
- If you see multiple fees for a single wire, compare timestamps and reference numbers; submit both entries for review if they appear duplicative.

How to avoid:
- Where possible, consider alternative transfer methods for domestic payments that do not incur the $15.00.

---

## ATM Fees

### Domestic out-of-network ATM usage
- Fee: $2.00 per transaction when using non‑Rho ATMs within the U.S.
- You may also see a separate surcharge from the ATM operator; this is set by the ATM owner.

Troubleshooting steps:
- Match the ATM withdrawal date/time and location to the fee posted.
- If you were using an in-network ATM but still see $2.00, provide the ATM address and receipt for review.

### Foreign (international) ATM withdrawals
- Fee: 2.5% of the withdrawal amount, with a minimum of $4.00.
- In addition, the ATM operator may add its own surcharge.

How the fee is calculated:
- The fee is the greater of:
  - Withdrawal amount × 2.5%
  - $4.00

Examples:
- Withdrawing 80.00 in local currency equivalent: 80.00 × 2.5% = 2.00; minimum $4.00 applies, so the fee is $4.00.
- Withdrawing 400.00 in local currency equivalent: 400.00 × 2.5% = 10.00; since this exceeds $4.00, the fee is 10.00.

If a foreign ATM fee looks incorrect:
- Confirm the final settled withdrawal amount (in USD equivalent) used for the percentage calculation.
- Check for any separate ATM-operator surcharge on your receipt.
- If you see both a foreign ATM fee and a domestic out-of-network fee for the same international withdrawal, share the transaction details for review.

---

## Sustainability Allocations Within Fees

Some fees on Hunter Green include a carbon-offset allocation. If you see a note or line item indicating a contribution tied to a fee:
- This does not increase the total you pay beyond the published fee amounts (e.g., $25.00, $15.00, $2.00).
- If you believe a separate charge was added in error rather than noted as an allocation within an existing fee, share the statement line items for review.

---

## Quick Reference: Fees Discussed Here

| Charge type                          | Amount/Calculation |
|-------------------------------------|--------------------|
| Monthly maintenance fee             | $25.00 |
| Waiver threshold (per period)       | $5,000 |
| Domestic wire (outgoing)            | $15.00 |
| Domestic out-of-network ATM         | $2.00 per transaction |
| Foreign ATM withdrawal              | 2.5% (minimum $4.00) |

---

## Requesting a Fee Review

Provide the following to expedite resolution:
- Statement period and the specific fee(s) in question
- For maintenance fee reviews: balance evidence relative to $5,000 during the period
- For domestic wire fees: wire date, amount, and reference
- For ATM fees: date/time, location, receipt (showing any operator surcharge), and the withdrawal amount used to compute the fee

Submit this information through your usual Rho support channel.

---

<!-- source: documents/doc_business_checking_accounts_hunter_green_010.json; id: doc_business_checking_accounts_hunter_green_010 -->
## Hunter Green Account: ATM Fees and Out-of-Network Usage

## Fee Summary

- Out-of-network (non‑Rho) ATM transactions (domestic): $2.00 per transaction
- International ATM withdrawals: 2.5% of the withdrawal amount, with a minimum of $4.00 per withdrawal
- Monthly ATM fee rebates for out-of-network usage: Up to $20 per month

Note: ATM owner/operator surcharges are set by the ATM and are separate from Rho fees.

## How Fees Apply

### Domestic out-of-network usage
- Each cash withdrawal at a non‑Rho ATM incurs a $2.00 fee.
- Any surcharge displayed by the ATM owner/operator will be charged in addition to the Rho fee.
- Eligible out-of-network ATM fees are automatically rebated until you reach the monthly cap of $20.

### International ATM withdrawals
- Each withdrawal outside the U.S. incurs a fee of 2.5% of the withdrawal amount, with a minimum charge of $4.00 per withdrawal.
- If the international withdrawal is made at a non‑Rho ATM, the $2.00 out-of-network fee also applies.
- ATM owner/operator surcharges at foreign ATMs may also be charged.
- Eligible out-of-network ATM fees are rebated up to the monthly maximum of $20.

## Calculating Your Total Cost

For each ATM withdrawal:
1. Add any ATM owner/operator surcharge shown at the terminal.
2. If the ATM is non‑Rho, add $2.00.
3. If the withdrawal is international, add 2.5% of the withdrawal amount (minimum $4.00).
4. Subtract any applicable rebates, up to a total of $20 per month.

## Examples

- Domestic, non‑Rho ATM, $100 withdrawal:
  - Rho out-of-network fee: $2.00
  - Plus any ATM owner surcharge
  - Rebated up to your remaining monthly $20 cap

- International ATM, $100 withdrawal:
  - International fee: 2.5% of $100 = $2.50, but minimum applies → $4.00
  - Out-of-network fee (if the ATM is non‑Rho): $2.00
  - Plus any ATM owner surcharge
  - Rebated up to your remaining monthly $20 cap

- International ATM, $400 withdrawal:
  - International fee: 2.5% of $400 = $10.00
  - Out-of-network fee (if the ATM is non‑Rho): $2.00
  - Plus any ATM owner surcharge
  - Rebated up to your remaining monthly $20 cap

## Posting and Visibility

- Fees and any related rebates appear as separate line items on your account activity and statements.
- You can track how much of the $20 monthly rebate you have used by reviewing your statement or recent transactions.

---

<!-- source: documents/doc_business_checking_accounts_lime_green_001.json; id: doc_business_checking_accounts_lime_green_001 -->
## Lime Green Business Checking: Complete Guide

## Key account values

| Item | Value |
| --- | --- |
| Monthly maintenance fee | $25.00 |
| Annual Percentage Yield (APY) | 1.5% |
| Minimum balance requirement | $5,000 |
| Daily transaction limit | $100,000 |

## Monthly maintenance fee
- You are charged $25.00 for premium account maintenance and dedicated service.
- The fee is drawn directly from the account. If your available balance is insufficient at assessment time, the charge posts when funds are available.

## Minimum balance requirement
- Maintain at least $5,000 to preserve account benefits and avoid balance-related charges that may apply when you are below the requirement.
- Practical tips:
  - Schedule large outgoing payments after confirming that the remaining balance will stay at or above $5,000.
  - Set balance alerts so you can move funds in advance if needed.

## Interest earnings
- Your account earns interest at an APY of 1.5%.
- Interest accrual is based on your balance; keeping funds in the account consistently helps maximize earnings.

## Daily transaction limit
- You can transact up to $100,000 per day across eligible outgoing activity.
- Plan ahead for high-payment days:
  - Confirm the remaining capacity before initiating additional payments.
  - If a single payment could exceed $100,000, split payments across days or queue them to post on different business days.


---

<!-- source: documents/doc_business_checking_accounts_lime_green_002.json; id: doc_business_checking_accounts_lime_green_002 -->
## Lime Green Account: Fee Waivers and Balance Requirements

## Monthly maintenance fee and how to waive it
- The monthly maintenance fee is $25.00.
- The fee is waived when your balance meets or exceeds $15,000 as defined for this account.
- If your balance falls below $15,000 during the evaluation period, the $25.00 may apply.

## Minimum balance requirement
- Keep your end-of-day balance at or above $5,000 to maintain account benefits and avoid balance-related charges that can trigger when you are below the requirement.
- Practical guidance:
  - Before sending payments, ensure your projected end-of-day balance remains at or above $5,000.
  - Use internal transfers to top up if you anticipate a shortfall.

## Overdrafts
- The overdraft fee is $0.00.
- To avoid negative balances:
  - Track pending debits before initiating new transfers.
  - Hold off on non-urgent payments until deposits have cleared.

## Quick reference

| Topic | Amount / Threshold |
| --- | --- |
| Monthly maintenance fee | $25.00 |
| Fee waiver balance threshold | $15,000 |
| Minimum balance requirement | $5,000 |
| Overdraft fee | $0.00 |

## How to check your fee waiver status
- Review your current balance and recent activity before the fee assessment date to ensure you are at or above $15,000.
- If you expect large outgoing payments, pre-fund the account so your balance remains comfortably above $5,000.


---

<!-- source: documents/doc_business_checking_accounts_lime_green_003.json; id: doc_business_checking_accounts_lime_green_003 -->
## Lime Green Account: Your Dedicated Account Manager

## Response commitments
- Direct messages receive a response within 2 business hours.
- When calling the priority line, the maximum expected wait is 6 minutes.

## How to reach your manager
- Send a secure message from within your account's support center and select the option to route to your dedicated manager.
- For urgent matters, call the priority support line; your call is queued with elevated priority and subject to the 6 minute maximum wait.

## Getting the most out of manager support
- Provide context upfront:
  - The specific transaction or transfer you need help with.
  - Any relevant dates and counterparties.
  - Screenshots of error messages (if applicable).
- Set your preferred contact method so your manager can follow up quickly.
- For time-sensitive requests, note the deadline in your initial message; your manager will respond within 2 business hours.

## Escalations
- If an issue requires faster handling than messaging, use the priority phone line for a live update within the 6 minute window.

## Referral program for Lime Green members

As a Rho-Bank checking account holder, you can refer other businesses to Lime Green and earn substantial rewards:

- **Your bonus**: $200 for each successful referral
- **Their bonus**: $150 welcome bonus for the referred business
- **Annual cap**: 12 referrals per year
- **Qualification**: Referred business must deposit $15,000 within 90 days
- **Eligibility**: You must have maintained checking account status with Rho-Bank for a minimum of 90 days.

Speak with your dedicated account manager for personalized referral strategies and tracking.

---

<!-- source: documents/doc_business_checking_accounts_lime_green_004.json; id: doc_business_checking_accounts_lime_green_004 -->
## Lime Green Account: Wire Transfer Pricing

## Outgoing wire fees
- Domestic outgoing wire: $10.00 per transfer.
- International outgoing wire: $25.00 per transfer.

## Incoming domestic wire allowance
- You receive up to 10 incoming domestic wires per monthly cycle at no charge.
- After you reach 10, additional incoming domestic wires may incur a fee.

## When fees are assessed
- Outgoing wire fees are deducted at the time the wire is sent.
- Incoming wire charges (if any apply after your 10 free incoming domestic wires) are assessed when the incoming wire posts.

## Tips for managing wire costs
- Consolidate payments when feasible so that fewer outgoing wires are needed.
- For expected high volumes of incoming domestic wires, track your count during the month to know how many of your 10 remain.

## Quick reference

| Wire type | Price/Allowance |
| --- | --- |
| Outgoing domestic | $10.00 |
| Outgoing international | $25.00 |
| Free incoming domestic wires per month | 10 |


---

<!-- source: documents/doc_business_checking_accounts_lime_green_005.json; id: doc_business_checking_accounts_lime_green_005 -->
## Lime Green Account: Interest and APY Explained

## Your APY
- Your account earns an Annual Percentage Yield of 1.5%.

## Compounding
- Interest is compounded daily.
- With daily compounding, interest accrues based on your daily balance and compounds at that cadence.

## How to maximize interest
- Keep funds deposited consistently so more of your balance accrues interest at 1.5%.
- Minimize idle funds in non-interest-earning destinations to allow your operating balance to benefit from daily compounding.

## Tracking your earnings
- Monitor your interest accrual within account activity and statements. Interest amounts reflect the APY of 1.5% with daily compounding.


---

<!-- source: documents/doc_business_checking_accounts_lime_green_006.json; id: doc_business_checking_accounts_lime_green_006 -->
## Lime Green Account: Mobile Deposits and Daily Limits

## Daily limits reference

| Category | Limit |
| --- | --- |
| Mobile check deposit (per day) | $15,000 |
| Total daily transaction capacity | $100,000 |

## Submitting a mobile check deposit
- Endorse the check and note that it is for mobile deposit only.
- Capture clear images on a flat, high-contrast surface and confirm the amount before submitting.
- Keep the physical check secured until you see the deposit marked as successfully posted.

## Managing your daily capacity
- Mobile deposits totaling more than $15,000 in a single day will be declined; submit remaining deposits on a subsequent day.
- All outgoing activity counts toward the daily ceiling of $100,000. If you are planning multiple payments, sequence them to remain under this limit.

## Troubleshooting common issues
- Image quality errors: Retake photos in good lighting and ensure all four corners are visible.
- Duplicate deposit warnings: Verify you have not previously submitted the same check.
- If a deposit is rejected, review the rejection message, correct the identified issue, and resubmit while staying within $15,000.


---

<!-- source: documents/doc_business_checking_accounts_lime_green_007.json; id: doc_business_checking_accounts_lime_green_007 -->
## Lime Green Account: ATM Access and Fee Rebates

## ATM Access

- You can use out-of-network ATMs for cash withdrawals. Each out-of-network ATM transaction is assessed a fee of $1.00.
- International (foreign) ATM withdrawals incur a fee equal to 1.5% of the withdrawal amount, with a minimum of $2.50 per withdrawal.

### Quick reference

| Item | Amount |
|---|---|
| Out-of-network ATM transaction fee (domestic) | $1.00 per transaction |
| Foreign ATM withdrawal fee | 1.5% of amount; minimum $2.50 |
| Monthly ATM fee rebate cap (out-of-network usage) | Up to $25 per month |

## ATM Fee Rebates

- Your account provides monthly rebates of eligible fees from out-of-network ATM usage, up to $25 per month.
- Rebates are applied until the monthly cap is reached; any eligible fees above the cap are your responsibility.
- You do not need to take additional action for eligible rebates—fees and corresponding credits will appear as separate line items on your account activity once processed.

### What counts toward the monthly cap

- Fees assessed for out-of-network ATM usage that are charged to your account are counted toward the $25 monthly rebate limit.

## How fees are calculated

- Domestic out-of-network usage: Each withdrawal is charged $1.00.
- Foreign ATM withdrawals: The fee is 1.5% of the withdrawal amount, with a minimum of $2.50. If the percentage-based amount is less than $2.50, the $2.50 minimum applies.

## Examples

- Domestic, multiple withdrawals:
  - If you make several out-of-network withdrawals in a month, each is charged $1.00. Eligible out-of-network ATM fees will be rebated up to a total of $25 for that month.

- Foreign withdrawal:
  - For a single international withdrawal, your fee is calculated at 1.5% of the withdrawn amount, subject to a $2.50 minimum. The applicable amount is charged at the time the transaction is processed.

## Tips to reduce fees

- Consolidate cash needs into fewer withdrawals to limit per-transaction charges of $1.00.
- Monitor your monthly total of out-of-network ATM fees to understand how close you are to the $25 rebate cap.

---

<!-- source: documents/doc_business_checking_accounts_lime_green_008.json; id: doc_business_checking_accounts_lime_green_008 -->
## Why am I being charged a fee on my Lime Green Account?

## Common reasons you may see a fee

You may see one or more of the following fees on your Lime Green Account:

- Monthly maintenance fee if your balance does not meet the waiver threshold
- Fees for sending domestic or international wire transfers
- Fees for using non‑Rho ATMs, including percentage‑based fees for foreign ATM withdrawals

### Quick reference

| Fee type | When it’s charged | Amount |
|---|---|---|
| Monthly maintenance fee | Your balance does not meet the waiver threshold | $25.00 |
| Domestic wire transfer | You send a domestic wire | $10.00 |
| International wire transfer | You send an international wire to a foreign bank | $25.00 |
| Non‑Rho ATM (U.S.) | You withdraw cash at a non‑Rho ATM in the U.S. | $1.00 |
| Foreign ATM withdrawal | You withdraw cash at an international ATM | 1.5% of the withdrawal amount, minimum $2.50 |

## Monthly maintenance fee

- You are charged $25.00 when your account balance does not meet $15,000.
- To avoid this fee, maintain a balance at or above $15,000.

## Wire transfer fees

- Domestic wires: Each outgoing domestic wire you send incurs a fee of $10.00.
- International wires: Each outgoing international wire to a foreign bank incurs a fee of $25.00.

## ATM‑related fees

- Non‑Rho ATMs in the U.S.: You are charged $1.00 per withdrawal when using a non‑Rho ATM.
- Foreign (international) ATMs: You are charged 1.5% of the withdrawal amount, with a minimum fee of $2.50.
  - How to estimate: Multiply your withdrawal amount by 1.5% and compare the result to $2.50. The higher number is the fee.

## How to confirm which fee was charged

1. Review your transaction history for a separate fee line item (for example, a description referencing maintenance, wire, or ATM).
2. Match the amount to one of the following:
   - $25.00
   - $10.00
   - $25.00
   - $1.00
   - For foreign ATM withdrawals, the greater of:
     - 1.5% of your withdrawal amount, or
     - $2.50

## Ways to avoid or reduce fees

- Maintain a balance of at least $15,000 to waive $25.00.
- Use Rho‑network ATMs to avoid the $1.00.
- Plan international cash needs to minimize the number of foreign ATM withdrawals subject to 1.5% (minimum $2.50).

## If you believe a fee is incorrect

- Gather details (date, amount, and description of the fee; related transaction, if any).
- Contact support with these details so we can review and correct any errors promptly.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_001.json; id: doc_business_checking_accounts_navy_blue_001 -->
## Navy Blue Business Checking: Complete Guide

## Key Account Costs and Limits

- Monthly maintenance fee: $0.00
- Annual Percentage Yield (APY) on balances: 0.5%
- Daily digital transfer limit: $25,000

### What you can expect day to day
- No minimum balance requirement, so you can use the account flexibly.
- Unlimited digital transfers within the daily limit of $25,000.
- Optional overdraft settings are available if you want coverage on eligible transactions.
- E-statements are included at no additional cost.

### Practical tips for managing your account
- Use e-statements to keep records organized and accessible.
- Plan larger transfers with the daily limit of $25,000 in mind; schedule across days if needed.
- Keep an eye on your balance to maximize earnings at 0.5%.

### Quick reference
| Item | Amount |
| --- | --- |
| Monthly maintenance fee | $0.00 |
| APY | 0.5% |
| Daily digital transfer limit | $25,000 |

## Business Referral Program

Grow your network and earn rewards by referring other businesses to Navy Blue:

| Referral Detail | Value |
| --- | --- |
| Your referral bonus | $100 |
| New business welcome bonus | $75 |
| Maximum referrals per year | 10 |
| Required qualifying deposit | $5,000 |
| Deposit must be made within | 90 days |
| Your account age requirement | 60 days |

To qualify: The referred business must open a Navy Blue account and deposit at least $5,000 within 90 days of account opening. Referrer eligibility requires having been a Rho-Bank checking customer for 60 days or more.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_002.json; id: doc_business_checking_accounts_navy_blue_002 -->
## Navy Blue Account: Overdraft Protection and Fees

## Overdraft options
You can choose whether transactions are covered when your available balance is not sufficient.

### If an overdraft occurs
- Overdraft fee per occurrence: $0.00
- The fee is assessed when a covered transaction settles into a negative available balance.

### Overdraft protection via linked account
- When enabled, funds can be transferred automatically from a linked eligible account to cover a shortfall.
- Transfer fee for overdraft protection: $0.00

### How to manage your settings
- In your online or mobile banking, navigate to account settings and choose your overdraft preference.
- If you enable protection, confirm the linked funding source and authorize automatic transfers.
- You can change your preference at any time before a transaction settles.

### When fees do not apply
- If a transaction is declined due to insufficient funds, no overdraft occurs and $0.00 does not apply.
- If overdraft protection fully covers the shortfall, only the protection transfer fee $0.00 may apply.

### Disputes and adjustments
- If you believe an overdraft was charged in error, contact support promptly with the transaction details.
- Reversals are evaluated case by case based on posting order and available balance at the time of settlement.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_003.json; id: doc_business_checking_accounts_navy_blue_003 -->
## Navy Blue Account: Wire Transfer Pricing

## Domestic wire fees

### Outgoing domestic wires
- Fee per outgoing domestic wire: $15.00

### Incoming domestic wires
- Free incoming domestic wires each month: 5
- Additional incoming domestic wires beyond the monthly free allotment may incur a fee.

## How fees are applied
- Outgoing wire fees are assessed when you submit the transfer.
- Incoming wire credits post to your account; any applicable fee after the free allotment is assessed separately.

## Tips to manage costs
- For frequent receipts, track your monthly count to make full use of the 5 free incoming wires.
- For payments you send regularly, consider scheduling patterns that align with your cash flow to minimize multiple outgoing submissions.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_004.json; id: doc_business_checking_accounts_navy_blue_004 -->
## Navy Blue Account: Interest Explained

## Your interest rate
- APY on your balance: 0.5%

## How interest is calculated
- Interest is compounded daily, which helps your balance grow as earned interest is added to your principal.

## Earning and visibility
- Interest begins accruing once funds are available in your account.
- You can track accrued and credited interest in your account activity and monthly statements.

## Rate changes
- The APY 0.5% may change at any time in accordance with your account terms and prevailing conditions.

## Tips to maximize earnings
- Keep funds on deposit to benefit from daily compounding.
- Monitor your balance and activity to ensure you maintain eligibility for interest accrual.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_005.json; id: doc_business_checking_accounts_navy_blue_005 -->
## Navy Blue Account: Mobile Deposits and Daily Limits

## Mobile check deposits
- Daily mobile deposit limit: $5,000
- Endorse checks according to the app instructions and submit clear images to avoid delays.

## Digital transfer limits
- Daily digital transfer limit: $25,000
- If your planned transfer exceeds $25,000, schedule it in multiple submissions across business days.

## ATM fee rebates
- Monthly cap on ATM fee rebates for out-of-network usage: 10
- Rebates are applied to qualifying ATM surcharge amounts up to the monthly cap.

## Best practices
- Deposit earlier in the business day to allow for review and availability under standard timelines.
- Retain original checks until you confirm the deposit has posted.
- Plan outgoing transfers with the daily ceiling of $25,000 in mind.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_006.json; id: doc_business_checking_accounts_navy_blue_006 -->
## Navy Blue Account: ACH Transfers and Processing Times

## Standard ACH timing
- Standard ACH transfers typically complete in 2 business days, depending on the receiving institution and submission time.

## Same-day ACH
- If available on your profile, you can request same-day ACH for an added fee of $5.00.
- Same-day requests must be submitted before the same-day cutoff displayed in your transfer workflow.

## Submitting ACH transfers
- Verify recipient details carefully prior to submission to avoid delays.
- Choose standard or same-day speed based on your timing needs and the fee $5.00.
- Monitor transfer status in your activity view; processing steps will update as the item is accepted and settled.

## Tips to avoid delays
- Schedule transfers earlier in the business day when possible.
- Ensure sufficient available balance before submission.
- For recurring payments, set up automated schedules to align with expected settlement windows.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_007.json; id: doc_business_checking_accounts_navy_blue_007 -->
## Navy Blue Account: Paper vs E-Statements

## E-statements
- E-statements are delivered electronically at no cost and are accessible in your online banking portal.
- You can download, search, and archive statements securely without waiting for mail delivery.

## Paper statements
- Monthly paper statement fee: $0.00
- Paper delivery requires a valid mailing address and may take additional time to arrive.

## Managing your preference
- In your document settings, select e-statements to receive statements electronically.
- If you switch from paper to electronic, future statements will be delivered online; historical documents remain available based on your retention settings.

## Recommendations
- Choose e-statements to streamline recordkeeping and reduce mailed documents.
- If you require mailed copies for internal processes, enable paper statements and review the monthly fee $0.00.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_008.json; id: doc_business_checking_accounts_navy_blue_008 -->
## Why am I being charged a fee on my Navy Blue Account?

## Common reasons you may see a fee

You may see a fee on your Navy Blue Account when you use specific services that carry charges. Review the scenarios below to identify the likely source.

| Fee or charge | When you’re charged | Amount | How to avoid next time |
|---|---|---:|---|
| Domestic wire transfer | You initiate a domestic wire | $15.00 per transfer | Use ACH for domestic payments when timing allows |
| Same-day ACH | You choose same-day ACH speed at submission | $5.00 per transfer | Select standard ACH speed |
| Out-of-network ATM (U.S.) | You withdraw cash at a non-Rho ATM in the U.S. | $2.50 per transaction | Use Rho ATMs |
| Foreign ATM withdrawal (international) | You withdraw cash at an ATM outside the U.S. | 3% of the withdrawal, minimum $5.00 | Minimize withdrawal frequency and amount combinations that trigger the minimum |

### Foreign ATM fee examples
- If you withdraw $80 abroad: 3% of $80 = $2.40, but the minimum is $5.00, so the fee is $5.00.
- If you withdraw $200 abroad: 3% of $200 = $6.00, which is above the $5.00 minimum, so the fee is $6.00.

## Fees you will not see on Navy Blue
- Monthly maintenance fee: $0.00
- Paper statement fee: $0.00
- Standard ACH transfers do not incur a fee; only same-day ACH carries the $5.00 charge when you select that option.

## How to confirm what fee you were charged
1. Open the transaction details for the item in question and note the payment method (wire, ACH with same-day speed, ATM withdrawal).
2. Compare the method and context to the table above to match the fee and amount (including the percentage/minimum for foreign ATM withdrawals).
3. For ATM transactions, confirm whether the withdrawal occurred in the U.S. (out-of-network fee applies) or abroad (foreign ATM fee applies).

## How to avoid or minimize future fees
- Use standard ACH instead of same-day ACH when delivery speed is not critical.
- Prefer ACH transfers over domestic wires when appropriate.
- Withdraw cash at Rho ATMs in the U.S. to avoid the $2.50 fee.
- When traveling internationally, plan fewer, larger withdrawals to reduce the impact of the 3% fee and the $5.00 minimum. 
- Opt for e-statements; there is no paper statement fee ($0.00). 

## If the charge still looks incorrect
Gather the transaction date, amount, and method, then contact support with those details so we can review the specific fee and correct any discrepancy.

---

<!-- source: documents/doc_business_checking_accounts_navy_blue_009.json; id: doc_business_checking_accounts_navy_blue_009 -->
## Navy Blue Account: ATM Fees and Out-of-Network Usage

## Where ATM fees apply for Navy Blue
- Out-of-network usage: Any transaction at a non‑Rho ATM is assessed a per‑transaction fee of $2.50.
- International usage: ATM cash withdrawals at foreign (international) ATMs are assessed a fee of 3% of the withdrawal amount, with a minimum of $5.00.
- Operator surcharges: The ATM owner may charge an additional surcharge at the terminal. This surcharge is separate from Rho fees.

## Fee schedule
| Scenario | Fee | Notes |
|---|---|---|
| Domestic out‑of‑network ATM transaction | $2.50 per transaction | Applies at non‑Rho ATMs in the U.S. |
| International ATM cash withdrawal | 3% of withdrawal amount (min. $5.00) | Applies at foreign ATMs outside the U.S. |
| Monthly rebates for out‑of‑network usage | Up to $10 per calendar month | Rebates are capped at the monthly limit. |

## How international ATM withdrawal fees are calculated
- Calculation: The fee equals the greater of:
  - 3% of the cash withdrawal amount, or
  - $5.00 (minimum)
- Threshold for the minimum to apply: The minimum applies when the withdrawal amount is less than or equal to $5.00 divided by 3%.

## When fees can combine
- If you use an international ATM that is also out‑of‑network, both the $2.50 out‑of‑network fee and the international withdrawal fee of 3% (minimum $5.00) can apply.
- ATM operator surcharges, if any, are in addition to the above.

## Monthly rebate details
- Rho rebates up to $10 in out‑of‑network ATM fees per calendar month.
- The monthly cap is the maximum total rebated; fees above this amount are your responsibility after the cap is reached.

## Tips to minimize ATM costs
- Use Rho ATMs whenever possible to avoid the out‑of‑network fee of $2.50.
- For international cash needs, consider making larger, less frequent withdrawals to reduce the impact of the $5.00 minimum relative to the withdrawal amount.
- Always review any on‑screen ATM operator surcharge disclosures before completing a transaction.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_001.json; id: doc_business_checking_accounts_sky_blue_001 -->
## Getting Started with Sky Blue: Startup Account Setup

## Verify Eligibility
- Confirm your company is within 4 years of formation.
- Check whether you meet the funding requirement: 0.

## Understand Key Cost Terms Before You Apply
- Your startup receives a free period of 6 months.
- After the free period, the monthly maintenance fee is $25.00.
- If your balance goes negative, the overdraft fee is $0.00.

## Prepare Your Application
- Gather company formation documents and ownership details.
- Be ready to provide basic business information and authorized signers.
- Plan initial account settings, such as user permissions and card controls, so you can activate quickly after approval.

## Submit and Configure
- Complete the online application and upload requested documents.
- After approval, log in to set user roles, spending controls, and alerts.
- Link external accounts to enable seamless transfers.

## Startup Referral Program
Help other startups get started with Sky Blue:
- Your bonus: $150 for each successful referral
- Their bonus: $250 welcome bonus
- Annual limit: 8 referrals per year

## First-Funding and Go-Live Checklist
- Make an initial deposit from a linked account.
- Confirm your free period of 6 months is visible in your billing section.
- Review your fee settings to ensure you understand the transition to $25.00 and the overdraft policy of $0.00.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_002.json; id: doc_business_checking_accounts_sky_blue_002 -->
## Sky Blue: Understanding Your Free Period

## What Your Free Period Covers
- Monthly maintenance fees are waived for 6 months.
- Your account features continue to function normally during this time.

## When It Begins and Ends
- The free period starts when your account is opened and runs for 6 months.
- You can track remaining time in your billing or plan details screen.

## What Happens After
- When the free period ends, the monthly maintenance fee becomes $25.00.
- No action is required to continue service; billing updates automatically.

## Managing Your Timeline
- Review your billing settings to confirm the free period end date.
- Set internal reminders to prepare for the transition to $25.00.

## Referral Program During Free Period
Even during your free period, you can participate in the referral program once eligible:
- Qualifying deposit: Referred startups must deposit at least $10,000 to trigger the bonus
- Time window: The deposit must be made within 90 days of account opening
- Your eligibility: Referrers must meet the 45-day tenure threshold based on their banking history with Rho-Bank.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_003.json; id: doc_business_checking_accounts_sky_blue_003 -->
## Claiming AWS Credits and Stripe Discounts

## AWS Credits
- Value: $2,750.

### How to Claim
- Open your perks portal and locate the AWS benefit.
- Follow the redemption flow to associate your AWS account.
- Confirm credit application status in your perks portal after submission.

## Stripe Processing Discount
- Discount on payment processing: 12.0%.

### How to Activate
- Access the Stripe perk link from your perks portal.
- Complete the partner verification steps and connect your Stripe account.
- Verify the applied discount in your Stripe dashboard after activation.

## Tips for a Smooth Redemption
- Use the same business identity details across partner portals.
- Keep confirmation emails or reference IDs for your records.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_004.json; id: doc_business_checking_accounts_sky_blue_004 -->
## Sky Blue: Burn-Rate Analytics and Runway Projections

## Access and Inclusion
- Burn-rate analytics are included at no extra cost: Yes.

## Using the Dashboard
- Open the analytics section to review monthly spend, inflows, and net burn.
- Categorize transactions to improve accuracy and trend visibility.

## Runway Projections
- The runway tool forecasts up to 18 months based on your historical burn and current balance assumptions.
- Adjust categorization and filters to reflect one-time or planned changes and refine the projection.

## Best Practices
- Reconcile transactions frequently so burn and runway reflect current operations.
- Annotate material changes such as new hires or major vendor shifts to inform stakeholders.
- Export visuals for sharing during planning sessions or board updates.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_005.json; id: doc_business_checking_accounts_sky_blue_005 -->
## Founder Cards: How to Request and Manage

## Requesting Founder Cards
- You can request up to 3.
- From your cards section, choose Add card, supply recipient details, and set spending controls.
- Select physical or virtual issuance, then confirm delivery or activation preferences.

## Managing Cards
- Activate, freeze or unfreeze, and replace cards from the card management screen.
- Adjust category controls, merchant restrictions, and individual limits for each cardholder.
- Review transactions in real time and reconcile expenses to maintain accurate records.

## Related Transfers That May Affect Card Workflows
- If you reimburse founders or fund settlements via domestic wire, the fee is $15.00.
- Your account includes 5 free incoming domestic wires per month, which can help when receiving reimbursements or capital infusions tied to card activity.

## Operational Tips
- Create a card policy for founders covering allowed merchants and required receipts.
- Use alerts for large or unusual transactions to speed up reviews.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_006.json; id: doc_business_checking_accounts_sky_blue_006 -->
## Sky Blue: Preparing Investor Reports

## Included Tools
- Investor-ready reporting tools are included: Yes.
- Burn-rate analytics are included and integrate with reporting: Yes.

## Building Your Investor Packet
- Choose the reporting period in your analytics or reporting section.
- Include key exhibits: cash position, operating inflows and outflows, burn summary, and runway overview.
- Add narrative context for material variances and one-time items.

## Workflow Tips
- Lock your dataset before exporting to prevent late changes.
- Attach notes explaining accounting treatments, vendor changes, or hiring plans.
- Export your packet and store a versioned copy for audit consistency.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_007.json; id: doc_business_checking_accounts_sky_blue_007 -->
## Mobile Banking and Deposits on Sky Blue

## Mobile Check Deposits
- Your daily mobile deposit limit is $25,000.
- Endorse the check, capture clear images, and submit through the mobile app.
- Monitor deposit status in your deposit history and retain the check until confirmation.

## Interest on Balances
- Your account earns an APY of 1.25%.
- Interest is compounded daily.

## ATM Access and Rebates
- Out-of-network ATM fees are rebated up to 15 per month.
- Keep ATM receipts and review posted rebates in your statements.

## Best Practices
- Use well-lit photos for deposits and avoid folded or damaged checks.
- Set balance and deposit alerts to track funds availability and interest accrual.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_008.json; id: doc_business_checking_accounts_sky_blue_008 -->
## After the Free Period: What Changes and What Stays

## What Changes
- The monthly maintenance fee becomes $25.00.
- Billing updates automatically; you will see the fee on your next statement after the transition.

## What Stays the Same
- Interest continues to accrue at 1.25% according to your account terms.
- Your existing users, cards, controls, and analytics remain active without interruption.

## About Eligibility Post-Onboarding
- Eligibility criteria tied to company age are evaluated when you open the account; the threshold is 4.
- Your account status after the free period does not require re-checking this onboarding criterion.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_009.json; id: doc_business_checking_accounts_sky_blue_009 -->
## Troubleshooting: Sky Blue Eligibility Issues

## Quick Checks
- Verify your company age is within 4. Confirm using formation documents that match your application details.
- Ensure you meet the funding requirement shown as 0. If documentation was unclear, provide updated evidence.

## If Your Free Period Is Missing or Incorrect
- Confirm your enrollment met the criteria for a free period of 6 months.
- Review your onboarding confirmation to see whether the free period was applied at account opening.

## How to Resolve Documentation Mismatches
- Re-upload formation documents if dates or legal names differ from what you submitted.
- Provide capitalization records or investor confirmations if funding details were questioned.
- Add a brief explanation letter to clarify name changes, conversions, or reorganizations.

## When to Contact Support
- If your records confirm compliance with 4 and 0 but your status has not updated, share copies of your formation certificate and funding proof.
- Include a screenshot of your plan details showing the expected 6 so support can reconcile your account configuration.

---

<!-- source: documents/doc_business_checking_accounts_sky_blue_010.json; id: doc_business_checking_accounts_sky_blue_010 -->
## Sky Blue Account: ATM Fees and Out-of-Network Usage

## Domestic out-of-network ATM usage (U.S.)

- When you withdraw cash at a non‑Rho (out‑of‑network) ATM in the U.S., you are charged an out‑of‑network ATM fee of $1.50 per transaction.
- ATM operators may impose their own surcharges at the terminal. These are separate from Rho’s fees and are disclosed on the ATM screen before you complete the withdrawal.

### Ways to minimize domestic fees
- Use in‑network ATMs when possible to avoid the out‑of‑network fee of $1.50.
- If you anticipate multiple withdrawals, consider taking out cash less frequently in larger amounts to reduce the number of per‑transaction fees.

## International ATM withdrawals

- For cash withdrawals at foreign (international) ATMs, you are charged 2% of the withdrawal amount, with a minimum fee of $3.00 per withdrawal.
- Local ATM operators may assess additional surcharges. These are set by the operator and are separate from Rho’s fees.

### Practical tips for international use
- Because a minimum fee of $3.00 applies, fewer, larger withdrawals may reduce the effective fee rate on small cash needs.
- Review the ATM’s on‑screen disclosures before confirming a withdrawal to see any operator surcharges.

## Monthly ATM fee rebates for out-of-network usage

- You are eligible for up to 15 in ATM fee rebates per month for out‑of‑network ATM usage.
- The rebate cap is monthly. If total eligible fees for out‑of‑network usage exceed 15 in a given month, any amount above the cap is your responsibility.

## Common scenarios

- Two domestic out‑of‑network withdrawals in one month:
  - You are charged $1.50 per withdrawal. If the total eligible out‑of‑network fees for the month remain within 15, they are rebated up to that monthly cap.

- International withdrawal of a small amount:
  - The fee is 2% of the withdrawal, subject to the minimum of $3.00 if the calculated percentage is lower.

## If something looks off

- Keep your ATM receipt and check your statement. If a fee or rebate does not appear as expected, contact support and include the date, location, and amount of the withdrawal so we can review it.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_001.json; id: doc_business_checking_accounts_true_blue_001 -->
## True Blue Business Checking: Complete Guide

## What you pay
- Monthly maintenance fee: $75.00

## Balance requirements
- Maintain at least $25,000 to keep the account in good standing and access premium features.

## Transactions included
- Transactions included per month: -1 (unlimited)

## Interest on balances
- Annual Percentage Yield (APY): 2.0%
- Interest accrues on your collected balance and is credited according to the account terms.

## Practical guidance
- Keep your end-of-day balance at or above $25,000 to avoid interruptions to premium capabilities.
- Use the account for high-volume activity without worrying about transaction limits, as the included transactions per month are -1.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_002.json; id: doc_business_checking_accounts_true_blue_002 -->
## True Blue Account: Fee Waivers and Balance Requirements

## Waiving your monthly maintenance fee
- You will be charged $75.00 each month unless you meet the waiver threshold.
- The monthly maintenance fee is waived when your balance is at least $50,000 during the statement period.

## Minimum balance requirement vs. fee waiver threshold
- Minimum balance requirement: $25,000 to maintain the account and access premium features.
- Fee waiver threshold: $50,000 to waive the $75.00 monthly maintenance fee.
- Falling below $25,000 may limit access to premium features until your balance is restored.

## Overdrafts and shortfalls
- If your balance goes negative, a per-occurrence overdraft fee of $25.00 may apply.

## How to avoid fees
- Maintain a balance of at least $50,000 to waive the monthly maintenance fee.
- Set internal processes to monitor balances against both $25,000 and $50,000.
- If a shortfall is anticipated, transfer funds promptly to avoid the $25.00 and preserve eligibility for the fee waiver.

## True Blue Referral Program

Refer other high-volume businesses to True Blue and earn significant rewards:

| Benefit | Amount |
| --- | --- |
| Referrer bonus | $350 per referral |
| New member bonus | $250 |
| Maximum referrals per year | 15 |
| Qualifying deposit | $50,000 |
| Deposit window | 120 days |
| Account age requirement | 90 days |

### Referral requirements
- The referred business must deposit $50,000 within 120 days of opening their True Blue account.
- Eligibility is based on how long you've been a Rho-Bank checking customer. The account age threshold is 90 days, calculated from when you opened your oldest checking account.
- Referral bonuses are paid after qualification is confirmed and are subject to the annual limit of 15.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_003.json; id: doc_business_checking_accounts_true_blue_003 -->
## True Blue Account: Cash Management Dashboard

## Included access
- Cash Management Dashboard included at no additional cost: Yes

## Bulk payment templates
- You can save up to $100 bulk payment templates for recurring or multi-recipient disbursements.

## How to use the dashboard for high-volume activity
- Create and manage templates for payroll runs, vendor batches, and recurring payouts.
- Assign approval roles within your internal process before releasing payments.
- Reuse templates to reduce manual entry and minimize errors.

## Template management best practices
- Keep template names descriptive to streamline approvals.
- Periodically review inactive templates and archive those you no longer need to stay within the $100 allowance.
- Validate recipient details within each template prior to release.

## Troubleshooting access
- If you cannot see dashboard features that should be included, confirm that dashboard access is enabled (it is included at no extra cost: Yes), then refresh your session and retry.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_004.json; id: doc_business_checking_accounts_true_blue_004 -->
## True Blue Account: Treasury Services Integration

## Pricing
- Monthly fee to link your account to treasury services: $0.00
- Cash Management Dashboard access is included at no additional cost: Yes

## How to connect
- Submit a request to enable the treasury link from your administrative profile.
- Confirm authorized company signers are assigned for integration approvals.
- Complete credential exchange with your treasury provider and finalize the connection.

## Operational considerations
- Verify that account permissions mirror your internal control policies before activating the link.
- Reconcile the first file exchange after activation to confirm end-to-end connectivity.

## Support
- If the link does not appear after approval, confirm the integration is active and that dashboard access is enabled (included: Yes).

---

<!-- source: documents/doc_business_checking_accounts_true_blue_005.json; id: doc_business_checking_accounts_true_blue_005 -->
## True Blue Account: Payroll Processing Discounts

## Discount details
- Payroll processing discount for account holders: 20.0%

## How to apply the discount
- Enroll your payroll provider using the same legal entity details as your account.
- Provide proof of account ownership when requested.
- Confirm that the 20.0% discount is reflected on your payroll provider billing before your next cycle.

## Ongoing verification
- Periodically review your payroll invoices to ensure the discount remains applied.
- If the discount drops off due to a provider change or entity update, re-verify your account status and request reinstatement.

## Troubleshooting
- If you do not see the 20.0% reduction, confirm your payroll provider supports the discount and that your account is in good standing.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_006.json; id: doc_business_checking_accounts_true_blue_006 -->
## True Blue Account: Wire Transfers and Free Wires

## Included free domestic wires
- Free outgoing domestic wires per month: 10
- Free incoming domestic wires per month: 15

## Reduced fee after free wires are used
- Each additional domestic wire after your included free wires: $5.00 per transfer.

## How to avoid unexpected charges
- Track your used free wires so you know when additional wires will be billed at $5.00.
- Batch payments when possible to remain within your included monthly free wires.

## Operational notes
- If a wire is canceled or returned, the reversal does not automatically restore a free wire; check your monthly usage before initiating additional transfers.
- Always verify recipient details before release to avoid re-sending and incurring additional charges.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_007.json; id: doc_business_checking_accounts_true_blue_007 -->
## True Blue Account: Same-Day ACH and Mobile Deposits

## Same-day ACH
- Same-day ACH transfers included at no additional fee: Yes
- Submit ACH files as same-day when time-sensitive; designate the correct same-day option during initiation.

## Mobile check deposits
- Daily mobile deposit limit: $50,000
- If a deposit would put you over $50,000 for the day, wait until the next business day or split deposits across days.

## ATM fee rebates
- Maximum ATM fee rebates per month for out-of-network usage: $30
- Retain your ATM receipts and ensure the rebated amount does not exceed $30 in a monthly cycle.

## Best practices
- Use same-day ACH for urgent disbursements and standard ACH for routine payments to optimize cost and speed.
- Endorse checks clearly and verify amounts before mobile deposit to avoid rejection within the daily limit.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_008.json; id: doc_business_checking_accounts_true_blue_008 -->
## True Blue Account: Interest and APY Explained

## Your APY
- The account earns an Annual Percentage Yield (APY) of 2.0% on eligible balances.

## How interest accrues
- Interest compounds daily, which increases the amount of interest credited over time compared to less frequent compounding.

## Crediting
- Interest is calculated on collected balances and credited according to the account terms.

## Maximizing what you earn
- Keep funds in the account continuously so more of your balance benefits from daily compounding at 2.0%.
- Avoid unnecessary transfers out of the account if you aim to maximize compounding effects.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_009.json; id: doc_business_checking_accounts_true_blue_009 -->
## True Blue Account: Dedicated Support and Response Times

## Guaranteed response time
- Dedicated support targets a first response within 1 business hour(s).

## What to include in your request
- Your account name and last four digits of the account number
- A concise description of the issue
- Relevant transaction IDs or payment references

## Escalation
- If your issue requires specialized handling, the team will escalate after the initial response if not resolved within the 1 business hour window.

## Cash deposit questions we can resolve quickly
- Per-transaction cash deposit fee: $0.00
- Support can confirm recent cash deposits, investigate discrepancies, and provide deposit confirmation documentation on request.

## Best practices for faster resolution
- Submit one ticket per issue with complete context.
- Attach screenshots or export files when reporting posting or reconciliation concerns.
- Keep your contact information up to date to avoid delays in follow-up.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_010.json; id: doc_business_checking_accounts_true_blue_010 -->
## Why am I being charged a fee on my True Blue Account?

## Common reasons you’re seeing a fee

Below are the most common fee types that can appear on a True Blue account and why they’re charged.

| Fee type | When you’ll see it | Amount posted |
|---|---|---|
| Monthly Maintenance Fee | Your qualifying balance did not meet the waiver threshold for the applicable evaluation period | $75.00 (waived when balance requirement of $50,000 is met) |
| Domestic Wire Transfer Fee | You sent a domestic wire from your account | $5.00 per outbound domestic wire |
| Out-of-Network ATM Fee | You completed a transaction at a non‑Rho ATM in the U.S. | $1.00 per transaction |
| Foreign ATM Withdrawal Fee | You withdrew cash at an international (non‑U.S.) ATM | 2% of the withdrawal amount; minimum $3.00 |

### Example for foreign ATM fee
- If you withdraw $200 at a foreign ATM, the fee is 2% of $200 ($4). Because $4 exceeds the minimum $3.00, $4 would post.

## How to confirm which fee was charged

1. Check your latest statement or transaction history for the fee line item and posted amount.  
2. Match the posted amount to the fees above:
   - $75.00 typically indicates the Monthly Maintenance Fee.
   - $5.00 typically indicates a Domestic Wire Transfer Fee.
   - $1.00 typically indicates an Out-of-Network ATM Fee.
   - A calculated amount equal to 2% of your ATM withdrawal (or $3.00, whichever is higher) indicates a Foreign ATM Withdrawal Fee.
3. For the Monthly Maintenance Fee, compare your balance during the billing period to the waiver threshold of $50,000.

## How to reduce or avoid future fees

- Maintain at least $50,000 to have the $75.00 waived.  
- Use Rho in‑network ATMs to avoid the $1.00.  
- When abroad, be aware that each cash withdrawal will incur 2% of the withdrawal amount, with a minimum of $3.00.  
- Send domestic wires only when necessary to limit paying $5.00 per wire.

## Need help?

If you believe a fee was posted in error, gather the transaction date, amount, and any related activity (e.g., wire reference or ATM withdrawal details) and contact support for a review.

---

<!-- source: documents/doc_business_checking_accounts_true_blue_011.json; id: doc_business_checking_accounts_true_blue_011 -->
## True Blue Account: ATM Fees and Out-of-Network Usage

## Fees at a glance

| Transaction type | Where it applies | Fee |
|---|---|---|
| Out-of-network ATM withdrawal | Domestic (U.S.) non-Rho ATMs | $1.00 per transaction |
| Foreign ATM cash withdrawal | International ATMs | 2% of the withdrawal amount; minimum $3.00 per withdrawal |
| Monthly ATM fee rebates (cap) | Out-of-network ATM usage | Up to $30 per month |

Note: ATM owners may assess their own surcharges on out-of-network transactions. Those surcharges are separate from Rho’s fees.

## Domestic out-of-network ATM usage (U.S.)

- When you use a non-Rho ATM domestically, you are charged $1.00 per transaction.
- The ATM owner may also charge a separate surcharge at the terminal; you can accept or cancel the transaction after the surcharge is disclosed.

Example:
- If you complete 5 out-of-network withdrawals in a month, Rho’s fees would total 5 × $1.00. Any ATM owner surcharges would be in addition to this amount.

## International ATM withdrawals

- For cash withdrawals at foreign (international) ATMs, the fee is 2% of the withdrawal amount, with a minimum of $3.00 per withdrawal.
- The percentage is applied to each withdrawal; if the calculated amount is below $3.00, the minimum applies.

Examples:
- $100 withdrawal: 2% = $2.00, which is below the $3.00 minimum, so the fee is $3.00.
- $200 withdrawal: 2% = $4.00, so the fee is $4.00.

## Monthly ATM fee rebates

- You can receive up to $30 in ATM fee rebates per month for out-of-network ATM usage.
- The cap is applied on a monthly basis; once total eligible ATM fees reach $30 for the month, no additional ATM fee rebates are provided for that month.

Examples:
- If your monthly out-of-network ATM fees total $12, up to $12 may be rebated (within the $30 cap).
- If your monthly out-of-network ATM fees total $36, the maximum rebate is $30.

## Tips to manage costs

- Prefer Rho ATMs to avoid the $1.00 out-of-network fee.
- Abroad, consider fewer, larger withdrawals to reduce the impact of the $3.00 per-withdrawal minimum.
- Track your monthly ATM fees so you know when you are approaching the $30 cap.

---

<!-- source: documents/doc_business_checking_accounts_world_blue_001.json; id: doc_business_checking_accounts_world_blue_001 -->
## Getting Started with World Blue International Checking

## Quick checklist before you begin
- Confirm you can maintain at least $10,000 across currencies to keep the account in good standing
- Be aware of the monthly maintenance fee of $50.00
- Decide which of the up to 35 supported currencies you plan to hold and transact in
- Verify that your intended counterparties and destinations are within the $140 supported regions for sending and receiving payments

## Initial setup steps
- Fund your account so you can meet ongoing balance needs
- Add the currency wallets you will use for operations and settlements
- Set a primary operating currency for reporting and reconciliation
- Configure payee profiles for your frequent counterparties within the supported regions
- Review user access and prepare to assign permissions based on roles and responsibilities

## Key thresholds and limits at a glance

| Item | Value |
|---|---|
| Monthly maintenance fee | $50.00 |
| Minimum balance requirement | $10,000 |
| Supported currencies | 35 |
| Supported regions for payments | $140 |

## First-week best practices
- Keep an operating buffer above $10,000 to avoid service interruptions
- Start with a small set of currency wallets and expand as your payment flows stabilize
- Validate a test payment to a known counterparty in one of the supported regions and confirm posting and reconciliation
- Set alerts and reports aligned to your treasury cadence to monitor balances and activity

## Referring other businesses to World Blue

As a Rho-Bank checking account holder, you can refer other businesses to World Blue. To be eligible to refer:
- You must have maintained checking account status with Rho-Bank for at least 90 days

For a referral to qualify:
- The referred business must open a World Blue account
- They must deposit at least $25,000 within 90 days of account opening


---

<!-- source: documents/doc_business_checking_accounts_world_blue_002.json; id: doc_business_checking_accounts_world_blue_002 -->
## World Blue: How to Avoid Monthly Fees

## Know your thresholds
- The monthly maintenance fee is $50.00
- You can avoid the fee by maintaining an eligible balance at or above $25,000
- Always keep your total balance at or above $10,000 to maintain account status

## Practical tactics to stay above the waiver threshold
- Maintain a prudent buffer over $25,000 to accommodate FX movements and timing of payments
- Consolidate excess funds into the account ahead of major disbursements so you remain above $25,000 throughout the cycle
- Schedule recurring funding to top up balances before expected outflows
- Monitor balances in real time and set internal alerts that nudge you before you drop below $25,000

## Avoid avoidable charges
- Prevent overdrafts; an overdraft triggers a fee of $30.00 when the account goes negative
- Reconcile pending items and expected settlements so you do not rely on funds that are not yet available toward $25,000

## Verify and follow up
- At the end of each statement period, confirm whether you met $25,000
- If you believe the fee was assessed in error, document your balance history and contact support from within your dashboard


---

<!-- source: documents/doc_business_checking_accounts_world_blue_003.json; id: doc_business_checking_accounts_world_blue_003 -->
## Navigating Currency Conversions on World Blue

## Before you convert
- Ensure your requested conversion amount meets the minimum of $100
- Confirm the currencies involved are among the 35 supported options

## How quotes work
- Conversion quotes include a low-margin markup of 1.5% over the prevailing wholesale rate
- Your final trade ticket will display the effective rate and the converted amount before you submit

## Converting funds step by step
- Choose the source wallet and target currency
- Enter an amount that is at least $100
- Review the quote, which reflects the markup of 1.5%
- Submit the conversion and note the confirmation details for reconciliation

## Best practices
- Time conversions to your cash flow so you are not forced to convert during periods of reduced liquidity
- If you have multiple small needs, consider consolidating into fewer conversions so each meets $100
- Record the conversion reference alongside related invoices or payouts to streamline audits

## Conversion parameters

| Parameter | Value |
|---|---|
| FX markup | 1.5% |
| Minimum conversion amount | $100 |
| Currencies supported | 35 |


---

<!-- source: documents/doc_business_checking_accounts_world_blue_004.json; id: doc_business_checking_accounts_world_blue_004 -->
## Sending International Payments: SWIFT and SEPA Options

## Choose the appropriate network
- Use SWIFT for global counterparties where cross-border transfers are needed
- Use SEPA when paying euro-denominated recipients within the SEPA zone

## Fees and included transfers
- Outgoing SWIFT wires are $15.00 each, with 3 free outgoing SWIFT wires included per month
- Outgoing SEPA wires are $5.00 each

## Prepare and submit your payment
- Confirm recipient details and ensure the destination supports the chosen network
- Select SWIFT or SEPA, review the network-specific fee, and verify you have remaining free SWIFT wires this month if applicable
- Submit the payment and retain the confirmation reference for reconciliation

## Tips to minimize costs
- Schedule higher-priority SWIFT payments first to utilize your included 3 free allotment
- When paying euro-area recipients, prefer SEPA to leverage the lower fee of $5.00


---

<!-- source: documents/doc_business_checking_accounts_world_blue_005.json; id: doc_business_checking_accounts_world_blue_005 -->
## World Blue: Traveling Abroad with Your Business Account

## Using Your Account Abroad: Cash, Payments, and Controls

Traveling internationally with World Blue is straightforward. The following guidance covers how to access cash, move money, and manage team permissions while you’re on the road.

### Accessing Cash at Foreign ATMs

- You can withdraw local currency abroad without a foreign ATM fee from us.
- Our foreign ATM withdrawal fee is 0% of the withdrawal amount, with a minimum of $0.00.

ATM fee policy summary:
- Rho foreign ATM fee: 0% (minimum $0.00)
- Rebate of ATM operator surcharges: Up to $100 per month

Best practices when withdrawing:
- Choose to be charged in the local currency and decline “dynamic currency conversion” on the ATM to access low‑margin FX rates.
- Prefer bank‑branded ATMs; avoid independent kiosks in tourist areas when possible.
- Keep ATM receipts until your statement closes in case you need to reference fees.
- If multiple employees are traveling, consider setting withdrawal limits and time‑of‑day windows via role permissions.

### Sending and Receiving Payments While Abroad

- You can send and receive cross‑border payments in $140 countries/regions via SWIFT and, where eligible, SEPA.
- Use SEPA for euro‑area beneficiaries when available; use SWIFT for other destinations and currencies.

To send an international payment on the road:
1. Add or select the beneficiary.
2. Choose the payment network (SEPA where eligible, otherwise SWIFT).
3. Select the funding currency from your multi‑currency balances or convert before sending.
4. Enter amount and review the overview screen for currency and network details.
5. Submit and monitor delivery status in your activity feed.

Receiving payments while abroad:
- Share the correct currency‑specific receiving details from your account profile with overseas payers.
- If a payer requests network preference, provide SEPA details for euro payments within the SEPA area; otherwise provide SWIFT details.

### Depositing Funds While Traveling

- Mobile check deposit is available up to $20,000 per day.
- Tips for smooth deposits while abroad:
  - Use clear, well‑lit images on a flat, dark background.
  - Endorse checks as required and include any instructed phrases in the endorsement.
  - Retain the physical check securely until the deposit is confirmed.

### Managing Team Access and Approvals on the Road

Use tiered permissions to keep control while enabling travel flexibility:
- Create a “Travel” role with only the capabilities your travelers need (e.g., ATM withdrawals, card spend, or initiating—but not approving—international wires).
- Set per‑user spend limits and require approvals for high‑value SWIFT payments.
- Restrict who can add new international beneficiaries; require a second approver before first‑time payments.

### Pre‑Trip Checklist

- Confirm each traveler’s ATM PIN and test a small withdrawal before departure.
- Set or review withdrawal and spend limits appropriate for the trip’s costs.
- Pre‑add frequent international beneficiaries and verify their details.
- Ensure the right approvers will be available across time zones for urgent payments.

---

<!-- source: documents/doc_business_checking_accounts_world_blue_006.json; id: doc_business_checking_accounts_world_blue_006 -->
## Configuring Team Permissions on World Blue

## Plan your permission structure
- Map your roles across up to 4 tiers to align access with responsibilities
- Define which actions each tier can take, such as viewing balances, preparing payments, approving disbursements, or administering settings

## Create tiers and assign capabilities
- Name each tier to reflect its function and risk level
- Specify allowed actions for each tier, including access to accounts, payment creation, approval, and user management
- Set approval flows so sensitive actions require appropriate review before execution

## Add users and enforce least privilege
- Assign each team member to the lowest tier that enables their work
- Limit administrative access to a small group and separate payment preparation from approval across different tiers

## Ongoing governance
- Review tier memberships regularly and adjust when responsibilities change
- Use activity logs to confirm that approvals and changes align with your internal policy


---

<!-- source: documents/doc_business_checking_accounts_world_blue_007.json; id: doc_business_checking_accounts_world_blue_007 -->
## Earning Interest on Your World Blue Balance

## Rate and compounding
- Your USD balance earns an Annual Percentage Yield of 1.0%
- Interest is compounded daily

## How interest is applied
- Interest accrues on eligible USD funds held in the account and is credited in accordance with your statement cycle
- If you move funds between currencies, only USD balances accrue interest at 1.0%

## Monitoring your earnings
- Track accrued and credited interest in your account activity and statements
- Export transaction data to reconcile interest income in your general ledger

## Tips for maximizing earned interest
- Keep operational reserves in USD when appropriate so they benefit from compounding daily
- Align conversion and payout timing with your cash needs so idle USD balances remain interest-earning as long as practicable

## Referral bonuses for World Blue members

In addition to interest earnings, you can earn rewards by referring other international businesses to World Blue:

- **Your bonus**: $300 for each successful referral
- **Their bonus**: $200 welcome bonus for the new business
- **Annual limit**: 12 referral bonuses per calendar year

Referral bonuses are typically credited within 7-10 business days of qualification. Both accounts must remain in good standing for bonuses to be paid.


---

<!-- source: documents/doc_business_checking_accounts_world_blue_008.json; id: doc_business_checking_accounts_world_blue_008 -->
## Troubleshooting: My World Blue fee wasn't waived

## Check what was charged
- Confirm the amount matches the monthly maintenance charge: $50.00.
- Note the statement period and the posting date of the charge on your statement.

## Why your fee may not have been waived
- Balance threshold not met: Your account balance did not meet or exceed $25,000 during the waiver evaluation period for the statement cycle.
- Timing of deposits/credits: Funds that were pending or posted after the cycle’s cutoff would not count toward meeting $25,000 for that cycle.
- Multi-currency effects: If you hold balances in multiple currencies, the USD-equivalent total at the time of evaluation may have fallen below $25,000 due to exchange-rate movements.
- Intra-period dips: If your balance dropped below $25,000 at any point during the evaluation period, the waiver may not have applied.
- Reversals/adjustments: Chargebacks, refunds, or other adjustments posted before the evaluation could have reduced your qualifying balance.

Note: If you cannot view fees or statements due to your permission level, ask an administrator to verify on your behalf.

## How to self-audit quickly
1. Identify the exact statement cycle in which the fee posted.
2. Review your posted transactions and end-of-day balances for that cycle.
3. If you hold multiple currencies, estimate the USD-equivalent totals for those dates and compare your total to $25,000.
4. Look for any day or cutoff moment when the total may have fallen below $25,000, or when key deposits posted after the cutoff.

## If you believe the waiver should have applied
- Gather:
  - The statement showing the $50.00 charge
  - Your balance history for the cycle
  - Any notes on the timing of deposits and currency holdings
- Contact support and request a review of the waiver for that cycle. Indicate that your balances met or exceeded $25,000 and include your supporting details.
- If a correction is warranted, we will reverse the $50.00 for that cycle.

## Tips to avoid this next cycle
- Maintain a buffer above $25,000 to account for FX fluctuations.
- Ensure deposits post before the cycle cutoff; avoid relying on pending credits.
- Monitor balances near the end of the cycle, especially if holding multiple currencies.

---

<!-- source: documents/doc_business_checking_accounts_world_blue_009.json; id: doc_business_checking_accounts_world_blue_009 -->
## World Blue: Free International ATM Access

## What you pay at foreign ATMs

- Rho foreign ATM withdrawal fee: 0% (minimum $0.00)
- Foreign ATM fee rebates: Up to $100 per calendar month for fees charged by foreign ATM operators on cash withdrawals

You will not be charged a Rho fee for international ATM withdrawals. If the foreign ATM operator adds its own fee, we rebate those fees automatically up to the monthly cap.

### Snapshot of foreign ATM costs
| Item | Amount |
|---|---|
| Rho foreign ATM withdrawal fee | 0% |
| Rho foreign ATM withdrawal fee minimum | $0.00 |
| Maximum monthly rebate for foreign ATM fees | $100 |

## Monthly rebate rules

- Coverage: Rebates apply to fees assessed by foreign ATM operators on cash withdrawals.
- Cap: We rebate up to a total of $100 in a calendar month. Fees above this amount will not be reimbursed for that month.
- Posting: Rebates are issued automatically after the withdrawal and associated fee post to your account. No enrollment or receipt submission is required.

Tip: Keep your ATM receipt when a foreign ATM displays or charges a fee; it’s useful for reference if you need to follow up.

## How to make a fee-free withdrawal abroad

1. Use your card at an international ATM that accepts it.
2. When prompted, select a withdrawal from checking.
3. If asked about currency choice, choose to be charged in the local currency rather than having the ATM convert the amount.
4. Complete your withdrawal. If the ATM charges a fee, it will typically display it before you confirm.

## Example

- You withdraw the equivalent of $200 at a foreign ATM.
- Rho foreign ATM withdrawal fee: 0% with a $0.00 minimum, so you pay $0 to Rho.
- The ATM operator charges a $5 fee. We automatically rebate $5, counting toward your $100 monthly cap.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_001.json; id: doc_business_credit_cards_business_bronze_rewards_card_001 -->
## Business Bronze Rewards Card: How to Apply and Get Started

## Check Eligibility
- Meet a minimum personal FICO score of $660.
- If your business has established credit, a Dun & Bradstreet PAYDEX score of 20 or higher is helpful; it is not required for new businesses.

## What You Get Upon Approval
- Earn 1.0% cash back on eligible purchases.
- Annual fee: $0.00.
- Variable APR on carried balances: 20.49%.
- Your starting credit line will be at least $10,000.

## How to Apply
1. Complete the online application with your legal name, address, and Social Security number.
2. Provide basic business details such as legal business name, EIN (if available), entity type, and ownership information.
3. Consent to a personal credit check to evaluate your application against the minimum of $660.
4. If your business has a PAYDEX score, include it to help underwriting; a minimum of 20 is used when applicable.
5. Review and submit your application.

## After Approval: Get Set Up
- Activate your card as soon as it arrives.
- Add your card to your preferred digital wallet and configure card controls, alerts, and spending categories.
- Update your preferred payment method and schedule.

## Unlock the New Customer Promo
- Spend $10,000 in the first 2 months to receive a $500 statement credit.
- Track your progress in your account. Returns and credits reduce your qualifying spend.
- Plan larger purchases early so they count toward the $10,000 requirement within 2 months.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_002.json; id: doc_business_credit_cards_business_bronze_rewards_card_002 -->
## Business Bronze Rewards Card: Understanding Your 1% Cash Back Rewards

## Earning Cash Back
- You earn 1.0% cash back on eligible purchases charged to your account.
- Rewards are calculated on the net transaction amount after any credits or returns.

## Tracking Rewards
- Your rewards balance updates as purchases post to your account.
- You can monitor earned and available rewards in your account dashboard.

## Redeeming Rewards
- You can redeem once your available rewards balance is at least $37.
- Redemptions are applied to your account, typically as a statement credit.

## Tips to Maximize Rewards
- Consolidate everyday business spending on your card to grow rewards faster.
- Avoid returns or cancellations that reduce your net eligible spend and earned rewards.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_003.json; id: doc_business_credit_cards_business_bronze_rewards_card_003 -->
## Business Bronze Rewards Card: Exceptions and Exclusions

## Merchants Not Eligible for Cash Back
The following specific merchants earn **0% cash back** on your Business Bronze Rewards Card:

**Coworking Space Merchants:**
- WeWork
- Regus
- Industrious

**Payroll Processor Merchants:**
- Gusto
- ADP
- Paychex
- Rippling

**SaaS Subscriptions (after first 12 months only):**
The following SaaS merchants earn the 1.0% rate for the first 12 months of your subscription only. After the initial 12-month period, auto-renewals and continued subscription payments to these merchants earn 0% cash back:
- Slack
- Zoom
- HubSpot
- Salesforce

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_004.json; id: doc_business_credit_cards_business_bronze_rewards_card_004 -->
## Business Bronze Rewards Card: When and How Are Cash Back Rewards Paid?

## When Rewards Are Earned
- You earn cash back at the rate of 1.0% on eligible purchases when transactions post to your account.
- If a purchase is returned or credited, the associated rewards are reversed.

## How Rewards Are Paid
- Once your available rewards balance reaches $37, you can request redemption.
- Redemptions are applied to your card account, typically as a statement credit.

## Best Practices
- Schedule periodic redemptions once you meet the $37 threshold.
- Keep receipts and invoices for any disputed charges; adjustments can affect your rewards balance.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_005.json; id: doc_business_credit_cards_business_bronze_rewards_card_005 -->
## Business Bronze Rewards Card: Credit Limit and Spending Guidelines

## Your Credit Limit
- Your initial credit line will be at least $10,000 and may be as high as $50,000 based on underwriting.
- Underwriting considers your personal credit standing; applications should meet at least $660. If available, a business PAYDEX score of 20 or higher may be considered.

## Responsible Spending
- Keep spending within your assigned credit limit and monitor available credit before initiating large transactions.
- Pay down balances proactively to free up available credit for upcoming expenses.
- Avoid declines by confirming vendor billing dates and authorization holds.

## International Use
- For purchases made outside the United States or with non‑USD merchants, a foreign transaction fee of 2.75% applies to the converted amount.

## Requesting a Credit Line Review
- You can request a credit line increase after demonstrating consistent payment behavior and responsible utilization.
- Provide up-to-date financial information to support your request and allow time for underwriting review.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_006.json; id: doc_business_credit_cards_business_bronze_rewards_card_006 -->
## Business Bronze Rewards Card: No Annual Fee - What Does This Mean?

## What "No Annual Fee" Means for You
- You are not charged an annual membership fee; the annual fee is $0.00.
- You maintain full access to the card’s features without paying a yearly cost to keep the account open.

## Practical Implications
- All of your costs are tied to how you use the card, rather than a recurring membership charge.
- You can keep the account open for ongoing business spending without planning for an annual renewal bill.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_007.json; id: doc_business_credit_cards_business_bronze_rewards_card_007 -->
## Business Bronze Rewards Card: Making Payments and Managing Your Balance

## Interest on Carried Balances
- If you do not pay your statement balance in full by the due date, interest accrues at a variable rate of 20.49%.

## Payment Methods and Scheduling
- Set up recurring payments to automatically pay either your statement balance or a chosen fixed amount each cycle.
- You can also make one-time payments from your linked bank account at any time.

## Avoiding Fees and Managing Cash Flow
- Pay at least your minimum due by the due date on your statement to avoid a late fee of $32.50.
- Consider paying more frequently to reduce average daily balance and interest charges when carrying a balance at 20.49%.
- Monitor pending transactions and authorizations so you know what will post before your payment clears.

## If a Payment Is Late
- A late payment fee of $32.50 may be assessed, and interest continues to accrue at 20.49% on unpaid balances.
- Make the past‑due payment as soon as possible to minimize additional interest.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_008.json; id: doc_business_credit_cards_business_bronze_rewards_card_008 -->
## Business Bronze Rewards Card: Travel Benefits and Purchase Protection

## Using Your Card Internationally
- Purchases made outside the United States or with non‑USD merchants incur a foreign transaction fee of 2.75% on the converted amount.
- Some merchants abroad may process transactions in U.S. dollars; confirm the currency at checkout to understand whether the 2.75% will apply.

## Best Practices While Traveling
- Inform your team of expected travel dates and merchants to reduce the chance of declines.
- Keep contact details up to date so you can quickly verify unusual activity while abroad.

## Purchase Protection and Disputes
- Retain receipts and confirmations for travel and lodging. If goods are not delivered or services are not provided as agreed, you can initiate a dispute.
- Start disputes promptly and provide documentation (invoices, correspondence, cancellation confirmations) to support your claim.
- If a transaction is refunded, any associated rewards will be reversed accordingly.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_009.json; id: doc_business_credit_cards_business_bronze_rewards_card_009 -->
## Business Bronze Rewards Card: Adding Employee Cards to Your Account

## How Many Employee Cards You Can Issue
- You can add up to 7 employee cards under your business account.

## How to Add Employee Cards
1. From your account dashboard, open the card management section and choose Add employee card.
2. Enter the employee’s legal name, email, and mailing address for card delivery.
3. Assign role‑based permissions and set spend controls appropriate for the employee’s responsibilities.
4. Submit the request and track the card’s activation status.

## Managing Employee Cards
- Adjust spending controls, merchant category permissions, and alerts at any time for each employee card.
- If an employee leaves your company, lock or cancel their card immediately and reassign remaining budget as needed.
- Review transaction activity regularly to ensure spending aligns with your internal policies.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_010.json; id: doc_business_credit_cards_business_bronze_rewards_card_010 -->
## Business Bronze Rewards Card: New Customer Promo Offer Details

## Promotion Window
- This offer is available from 2025-10-01 through 2026-03-31.

## How to Qualify
- Make net new purchases totaling $10,000 within the first 2 months of account opening.
- After qualification, a $500 statement credit will be applied to your account.

## What Counts Toward the Threshold
- Only net purchases count; returns or credits reduce your qualifying total.
- Transactions must post to your account within 2 months to be included.

## Tracking and Fulfillment
- Track your progress toward the $10,000 requirement in your account dashboard.
- The $500 will appear on a future statement after qualification is confirmed.

## Tips for Success
- Plan larger purchases early in the period so they post within 2 months.
- Keep documentation of purchases in case a transaction posts later than expected.

---

<!-- source: documents/doc_business_credit_cards_business_bronze_rewards_card_011.json; id: doc_business_credit_cards_business_bronze_rewards_card_011 -->
## Business Bronze Rewards Card: Referral Program - Earn Rewards for Referring Businesses

## What You Can Earn
- Receive $75 for each successful referral.
- You can earn up to 7 referral bonuses per calendar year.

## What Makes a Referral Successful
- The referred business must be approved for the card.
- The referred business must complete at least $1,750 in net purchases within 90 days of account opening.

## How to Refer
1. Share your referral link or code with another business.
2. Ensure they apply using your link or enter your code during their application.
3. You will be notified when the referral is approved and has met the $1,750 requirement within 90 days.

## Tracking Your Bonuses
- Monitor referral status, qualifying spend progress, and paid bonuses in your account dashboard.
- If a referred account is closed or reversed, any unpaid referral bonus may be canceled.

## Best Practices
- Encourage referrals to complete their initial purchases early to meet the $1,750 requirement within 90 days.
- Remind referrals to use your link or code so your bonus is tracked correctly.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_001.json; id: doc_business_credit_cards_business_gold_rewards_card_001 -->
## Business Gold Rewards Card: Premium Business Credit Card Overview

## Eligibility
- Minimum personal credit score required: $735
- Minimum business credit score required on the PAYDEX scale: 67
- The card is designed for applicants with excellent personal credit and an established business credit history.

## Rewards Structure
- Operations spending earns cash back at 2.5%.
- All other purchases earn cash back at 1.0%.

## Pricing
- Annual fee: $200.00
- APR for carried balances: 17.99%

## Credit Limits
- Initial credit limits start at $37,500 and may reach up to $225,000, subject to credit approval and ongoing account review.

## Premium Access
- Airport lounge access is included as a premium benefit. Activation and usage details are provided in the lounge access guides.

## Application Tips
- Ensure your business credit profile is up to date to meet the 67 requirement.
- Verify your personal credit report is accurate and at or above $735.
- Prepare recent financial statements to support a credit limit request within the $37,500 to $225,000 range.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_002.json; id: doc_business_credit_cards_business_gold_rewards_card_002 -->
## Business Gold Rewards Card: Earning 2.5% Cash Back on Operations Spending

## How Earnings Work
- Eligible operations purchases earn cash back at 2.5%.
- Purchases that do not qualify as operations spend earn cash back at 1.0%.

## Posting of Rewards
- Cash back is calculated based on the merchant category code assigned by the merchant’s payment processor.
- Rewards typically appear after the transaction posts and clears. Returns or credits reduce earned cash back in the same statement period where possible.

## Ensuring You Get the Operations Rate
- Use merchants that are consistently categorized for operations needs, such as vendors for software, utilities, logistics, or business services.
- For recurring bills, confirm the merchant category remains aligned with operations functions to retain the 2.5% rate.

## Disputes and Reclassification Requests
- If a purchase you believe is operations-related does not earn at 2.5%, contact support with the transaction details and merchant information for review.

## Best Practices
- Centralize routine operational expenses on the card to maximize the 2.5% rate.
- Keep receipts and invoices that clearly reflect the operational nature of the purchase to support any category review.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_003.json; id: doc_business_credit_cards_business_gold_rewards_card_003 -->
## Business Gold Rewards Card: What Qualifies as Operations Spend?

## Qualifying Categories
Transactions commonly recognized as operations spend and eligible for 2.5% may include:
- Business utilities and telecommunications
- Cloud services and software subscriptions used for day-to-day operations
- Shipping, postage, and logistics providers
- Office supplies and routine maintenance services for business premises
- Professional services that support ongoing operations, such as bookkeeping or payroll administration

## How Classification Works
- Merchant category codes are assigned by the merchant’s payment processor. Your rate depends on how the merchant is coded, not the product or service description alone.

## Non-Qualifying Examples
- Cash-like transactions
- Peer-to-peer money transfers
- Debt repayments
- Transactions categorized as entertainment, personal, or non-business use

## Tips to Maintain Eligibility
- Confirm that key vendors are categorized consistently for business operations.
- Use dedicated vendors for recurring operational needs to reduce miscoding risk.
- If a transaction is misclassified, request a review and provide documentation that demonstrates its operational purpose.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_004.json; id: doc_business_credit_cards_business_gold_rewards_card_004 -->
## Business Gold Rewards Card: How to Access Airport Lounges Worldwide

## Your Lounge Access
- You receive 9 complimentary lounge visits per account year.
- Access is provided across 3 participating lounge networks.

## Getting Started
- Activate your lounge benefit in your account dashboard.
- Review participating lounges and entry requirements before you travel.

## At the Lounge Door
- Present your Business Gold Rewards Card and a valid boarding pass matching the name on the card account.
- Some lounges may request a government-issued ID that matches your boarding pass and card name.

## Tracking Your Visits
- Your remaining complimentary visits update in your account after each lounge check-in.
- If you exhaust the 9 allocation, standard lounge entry fees or restrictions may apply at the lounge’s discretion.

## Troubleshooting Access
- If your card is not recognized, ask the lounge to attempt manual validation and then contact support from your account.
- Carry a digital and physical card where possible to ensure successful scanning at different lounges.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_005.json; id: doc_business_credit_cards_business_gold_rewards_card_005 -->
## Business Gold Rewards Card: Lounge Access Network and Participating Airports

## Network Coverage
- Your benefit includes access to 3 lounge networks.
- You receive 9 complimentary visits per account year, usable across participating lounges.

## Finding Participating Lounges
- Use the lounge locator in your account to search by airport code or city.
- Filter by amenities relevant to your trip, such as quiet zones or workspace availability.

## Entry Notes
- Present the card, same-day boarding pass, and any identification requested by the lounge.
- Operating hours, capacity controls, and guest policies vary by lounge and are subject to change by the lounge operator.

## Tips for Smooth Entry
- Check lounge capacity status before arriving at the airport when available.
- Keep your account profile name consistent with your travel documents to avoid entry mismatches.
- If a lounge is unavailable, search nearby terminals or partner lounges within the same network.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_006.json; id: doc_business_credit_cards_business_gold_rewards_card_006 -->
## Business Gold Rewards Card: Adding Authorized Users with Lounge Access

## Authorized User Cardholder Setup
- You can add up to 37 employee cards to your account.
- Each authorized user receives their own card linked to the same account for simplified expense management.

## Lounge Access for Authorized Users
- Authorized users may access participating lounges subject to the same entry requirements as the primary cardholder.
- Lounge visits used by authorized users count toward the account’s total of 9 complimentary visits.

## How to Add Authorized Users
- From your account, navigate to Card Management and select Add Employee Card.
- Input the authorized user’s legal name and mailing details, then submit.
- Set individualized spending controls and category restrictions if desired.

## Best Practices
- Communicate lounge entry expectations to authorized users, including documentation they must present at entry.
- Monitor remaining complimentary visits so your team plans usage within the 9 allowance.
- Revoke or replace cards promptly when roles change to maintain security and benefit control.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_007.json; id: doc_business_credit_cards_business_gold_rewards_card_007 -->
## Business Gold Rewards Card: Annual Fee and Premium Benefits Guide

## Annual Fee
- The annual fee for the Business Gold Rewards Card is $200.00. It bills to your primary account each anniversary.

## Premium Lounge Access
- Your account includes 9 complimentary lounge visits per account year across participating networks.

## Travel Credits
- You receive annual travel credits totaling $200.
- Apply credits to eligible travel purchases by paying with your card; credits post automatically after eligibility checks.

## International Purchases
- Foreign transaction fee: 0%. Use your card abroad without added currency conversion fees from this charge.

## Concierge Services
- Concierge service included: Yes.
- Access assistance for travel planning, dining arrangements, and time-sensitive business needs through your account’s concierge channel.

## Managing Costs and Benefits
- Review your statement after the anniversary to confirm the $200.00 charge and the replenishment of 9 visits and $200 credits.
- Set alerts for large travel purchases to verify that credits post as expected.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_008.json; id: doc_business_credit_cards_business_gold_rewards_card_008 -->
## Business Gold Rewards Card: Travel Perks and Concierge Services

## Travel Credits
- Your account provides annual credits totaling $200.
- Use your card for eligible travel bookings; credits apply automatically once the charge is identified as eligible.

## Concierge Services
- Concierge included: Yes.
- Request support for itinerary planning, complex multi-stop trips, dining reservations, and urgent changes. Initiate requests from your account’s concierge portal.

## International Advantage
- Foreign transaction fee: 0%. This enables international purchases without added foreign transaction charges from this fee.

## Tips to Maximize Value
- Verify a travel purchase qualifies for credits before booking.
- For complex itineraries, submit concierge requests early with preferred dates, cabin classes, and flexibility parameters.
- Keep confirmation emails accessible in case the concierge or credits team requests verification.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_009.json; id: doc_business_credit_cards_business_gold_rewards_card_009 -->
## Business Gold Rewards Card: Maximizing Your Operations Rewards

## Align Spend to Operations Categories
- Route recurring operational expenses to your card to earn 2.5%.
- Confirm vendors’ merchant category codes align with operations-related categories; request a review if a vendor appears misclassified.

## Use Employee Cards Strategically
- Issue up to 37 employee cards to capture decentralized operational purchases under the same rewards structure.
- Set category and merchant-level controls to keep spending aligned with operations.

## Maintain Earning on Non-Operations Purchases
- When operations coding is not applicable, you still earn 1.0%.
- Separate discretionary or non-operational expenses to maintain visibility and simplify audits.

## Optimize Workflows
- Centralize billing for software and utilities under a single account to standardize coding and reduce missed rewards.
- Review statements for returns or credits that may adjust previously earned cash back, and verify corrections.
- Keep documentation for high-value operational purchases in case you need to substantiate category eligibility.

---

<!-- source: documents/doc_business_credit_cards_business_gold_rewards_card_010.json; id: doc_business_credit_cards_business_gold_rewards_card_010 -->
## Business Gold Rewards Card: Referral Program - Earn Rewards for Referring Businesses

## How the Referral Bonus Works
- Earn $200 for each successful referral who is approved and meets the qualifying spend.
- You can earn up to 8 referral bonuses per calendar year.

## Qualifying Spend Requirement
- The referred business must spend $7,500 within 90 from account opening to qualify your bonus.

## Program Timeline
- The referral program accepts new referrals until 2025-09-15. Referrals submitted after this date are not eligible.

## How to Refer
- Generate your unique referral link from your account’s referral center.
- Share the link directly with businesses that consent to receive it.
- Track application status and eligibility in the referral dashboard.

## Payouts
- Once the referred account is approved and completes $7,500 within 90, your $200 is queued for issuance to your account.

## Rules and Best Practices
- Self-referrals are not permitted.
- Share referral invitations only with contacts who have given permission to receive them.
- If a referral applies without your link, the referral may not be attributed.
- Program terms, eligible industries, and promotional availability may change without notice prior to 2025-09-15.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_001.json; id: doc_business_credit_cards_business_platinum_rewards_card_001 -->
## Platinum Rewards Card: Elite Business Credit Card Application

## Eligibility and Credit Standards
- Minimum personal credit score required: $765
- Minimum business credit score (PAYDEX) for established businesses: 77
- Carried balance APR: 16.99%

## Credit Limits
- Minimum approved credit limit: $75,000
- Maximum available credit limit: $400,000

## How to Apply
- Prepare business legal details, ownership structure, and verification documents that substantiate established operations and strong credit history.
- Ensure the primary owner or officer meets the minimum personal credit threshold and is prepared to authorize a credit review.
- Provide recent business financials and bank references to support the requested credit limit within the available range.
- Submit the application through your online dashboard or with assistance from a commercial lending specialist; include accurate contact information for follow-up.

## Underwriting Review
- Your application is evaluated against both personal and business credit standards, including $765 and 77.
- Requested limits are aligned with financial capacity and may be adjusted within $75,000 to $400,000.
- If approved, your account will reflect the applicable APR for carried balances of 16.99%.

## Tips for a Smooth Review
- Match your requested limit to demonstrated cash flow and liquidity.
- Provide consistent legal names across all documents and tax records.
- Respond promptly to any verification requests to avoid processing delays.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_002.json; id: doc_business_credit_cards_business_platinum_rewards_card_002 -->
## Business Platinum Rewards Card: Earning 4% Cash Back

## Eligible Categories for Enhanced Earnings
- Travel, software, and media advertising purchases earn 4.0%.
- Typical qualifying transactions include airfare, hotels, car rentals, rideshare, SaaS subscriptions, cloud hosting, and digital ad placements when coded to those categories.

## Other Purchases
- Purchases outside those categories earn 1.5%.

## How Rewards Accrue
- Cash back is calculated on net purchases after returns or credits.
- Transactions must be submitted by merchants under eligible category codes to receive the enhanced rate of 4.0%.
- Cash equivalents, balance transfers, and fees do not earn cash back.

## Best Practices
- Confirm that your vendors process payments under the appropriate merchant category.
- Keep invoices and receipts for category review if you believe a purchase should qualify for 4.0%.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_003.json; id: doc_business_credit_cards_business_platinum_rewards_card_003 -->
## Business Platinum Rewards Card: Which Media and Advertising Expenses Qualify?

## Qualifying Media and Advertising Purchases
- Digital advertising on major online platforms when processed under advertising or media merchant categories.
- Search engine marketing, social media ads, programmatic display, and retargeting buys.
- Streaming audio and video media placements when billed by media networks or ad platforms.
- Direct buys from publishers and networks where the merchant category code reflects advertising or media services.

## What Typically Does Not Qualify
- Creative agency retainers, consulting, or production costs if billed under professional services categories.
- Public relations services, talent fees, or event sponsorships coded outside advertising or media categories.
- Invoices routed through non-media intermediaries that use general business services merchant codes.

## Earning Rate
- Qualifying media and advertising transactions earn 4.0% when the merchant submits the charge under an eligible category.

## Tips to Ensure Proper Categorization
- Request direct billing from the advertising or media platform rather than via agencies.
- Verify how the merchant classifies transactions before completing large media buys.
- Keep documentation for any review in case a charge posts under a non-qualifying category.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_004.json; id: doc_business_credit_cards_business_platinum_rewards_card_004 -->
## Business Platinum Rewards Card: How to Use the Concierge Travel Desk

## Accessing the Desk
- Use your online portal or mobile app to message the concierge team.
- Provide traveler profiles and company travel guidelines to streamline booking.

## What to Include in Your Request
- Traveler names and preferences, origin and destination, and desired date ranges.
- Fare or rate preferences, cabin or room types, loyalty program IDs, and any approval requirements.
- Payment authorization using your card.

## Availability
- Concierge travel desk availability: Yes

## Confirmation and Ticketing
- Review itineraries and fare rules sent by the concierge before authorizing ticketing.
- Request consolidated invoices when booking multi-leg or multi-traveler trips.

## Changes and Support
- Share booking references for modifications or disruptions so the concierge can rebook promptly.
- Save confirmation emails or documents for reconciliation and expense reporting.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_005.json; id: doc_business_credit_cards_business_platinum_rewards_card_005 -->
## Business Platinum Rewards Card: Travel Planning and Booking Assistance Services

## Planning and Research
- Receive curated flight, hotel, and car options aligned to your corporate travel preferences.
- Get recommendations that balance schedule, policy, and overall trip value.

## Booking and Management
- Request reservations for flights, hotels, cars, and rail according to traveler profiles and loyalty IDs.
- Ask for fare rules and cancellation flexibility to match your risk tolerance.

## Disruption Handling
- Get assistance with delays, cancellations, and rebookings on active itineraries.
- Ask the team to monitor critical segments and secure alternatives as needed.

## Group and Executive Travel
- Coordinate multi-traveler itineraries and meeting blocks with negotiated rates where available.
- Request VIP handling for executives including preferred seating and priority arrangements.

## Availability
- Concierge travel desk availability: Yes

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_006.json; id: doc_business_credit_cards_business_platinum_rewards_card_006 -->
## Business Platinum Rewards Card: Premium Travel Benefits and Insurance Coverage

## Airport Lounge Access
- Unlimited lounge visits included: Yes

## Annual Travel Credits
- Annual travel credits available: $400
- Apply credits to eligible travel purchases as outlined in your benefits guide.

## Travel Insurance
- Maximum coverage per trip: $62,500
- Use your card for eligible travel purchases to activate coverage.
- Keep receipts and confirmations; contact the claims administrator promptly after an incident.

## Purchase Protection
- Maximum per claim: $17,500
- Coverage applies to eligible items purchased with your card and within the stated benefit window.

## International Purchases
- Foreign transaction fee on international purchases: 0%
- Pay in local currency where appropriate to maximize acceptance and clarity of charges.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_007.json; id: doc_business_credit_cards_business_platinum_rewards_card_007 -->
## Business Platinum Rewards Card: Software and Cloud Services - Qualifying Purchases

## Qualifying Software and Cloud Purchases
- SaaS subscriptions and enterprise software licenses billed by software providers.
- Cloud infrastructure, platform, and storage services billed by cloud vendors.
- Developer tools, analytics platforms, and productivity suites billed under software or cloud services categories.

## Earning Rates
- When merchants classify transactions as software or cloud services, you earn 4.0%.
- If a purchase does not fall under those categories, it earns 1.5%.

## Common Exclusions
- Hardware, peripherals, or on-premise equipment billed as physical goods.
- Professional services, implementation, or consulting billed under services categories.
- Telecom or internet access charges not categorized as software or cloud.

## Tips for Proper Categorization
- Purchase directly from software or cloud vendors rather than general resellers when possible.
- Confirm merchant category coding for large renewals to ensure the enhanced rate of 4.0%.
- Keep invoices for category review if a charge appears misclassified.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_008.json; id: doc_business_credit_cards_business_platinum_rewards_card_008 -->
## Business Platinum Rewards Card: Understanding Your Annual Fee and Premium Perks

## Annual Fee Structure
- Standard annual fee: $450.00
- First-year promotional annual fee: 0

## Premium Perks Included
- Airport lounge visits unlimited: Yes
- Annual travel credits: $400
- Travel insurance maximum per trip: $62,500
- Purchase protection maximum per claim: $17,500
- Foreign transaction fee on international purchases: 0%
- Dedicated account manager assigned: Yes

## How Fees Are Assessed
- The annual fee is billed to your account and renews automatically unless the account is closed before renewal.
- If the promotional first-year fee applies, your first statement will reflect 0 for that period.

## Getting the Most from Your Perks
- Enroll eligible travel services early to use $400.
- Add traveler and loyalty details to streamline lounge access and insurance eligibility.
- Use your card for covered purchases to activate benefits tied to $17,500 and $62,500.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_009.json; id: doc_business_credit_cards_business_platinum_rewards_card_009 -->
## Business Platinum Rewards Card: Dedicated Account Support and Priority Service

## Dedicated Account Management
- Dedicated account manager assigned: Yes
- Your manager assists with card setup, policy configuration, and ongoing optimization.

## Employee Card Management
- Maximum number of employee cards that can be issued: 75
- Request cards with tailored spending controls and category restrictions.
- Replace, suspend, or reissue cards quickly through your manager or the admin portal.

## Priority Support
- Escalate urgent items such as fraud concerns, credit line adjustments, and travel booking issues.
- Receive proactive reviews of account activity to align limits and controls with your business needs.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_010.json; id: doc_business_credit_cards_business_platinum_rewards_card_010 -->
## Business Platinum Rewards Card: Business Travel Itinerary Management

## Submitting Itineraries
- Share planned trips with the concierge team to centralize bookings and confirmations.
- Provide traveler profiles and preferences so itineraries reflect policy and comfort standards.

## Updates and Changes
- Send modification requests referencing your booking locator to adjust dates, routes, or room types.
- Ask the team to synchronize changes across flights, hotels, and ground transport.

## Disruption Support
- Request proactive monitoring on critical segments and alternative routing when disruptions occur.
- Keep digital copies of confirmations for quick reissue if needed.

## Availability
- Concierge travel desk availability: Yes

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_011.json; id: doc_business_credit_cards_business_platinum_rewards_card_011 -->
## Business Platinum Rewards Card: New Customer First Year Fee Waiver

## Promotion Window
- Offer start date: 2025-11-01
- Offer end date: 2026-02-28

## First-Year Annual Fee
- First-year annual fee for new customers: 0
- After the first year, the standard annual fee applies: $450.00

## How the Waiver Is Applied
- The fee waiver is reflected on your account during the first year of membership, provided your account is opened within the promotion dates.
- If you upgrade or change products during the promotional period, the waiver continues only if the account remains eligible.

## Eligibility Guidelines
- Offer is for new customers only and applies to new accounts opened within the promotion window.
- The account must remain open and in good standing to retain the waived first-year fee.

---

<!-- source: documents/doc_business_credit_cards_business_platinum_rewards_card_012.json; id: doc_business_credit_cards_business_platinum_rewards_card_012 -->
## Business Platinum Rewards Card: Referral Program - Earn Rewards for Referring Businesses

## How the Referral Bonus Works
- Share your referral through the designated channel. When the referred business is approved and completes qualifying spend of $15,000 within 135 days from account opening, you earn a bonus of $300.

## Annual Limits
- You can earn up to 11 referral bonuses per calendar year.

## Qualification Tips
- Encourage the referred business to use the card for eligible purchases promptly after activation to meet $15,000 within the allowed period.
- Ensure the referral is submitted before the application so it is properly attributed.

## Payout and Compliance
- Bonuses are credited to your account after verification that approval and qualifying spend requirements have been met.
- Referrals should comply with applicable marketing and solicitation rules; only share referral information with contacts who have consented to receive it.

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_001.json; id: doc_business_credit_cards_business_silver_rewards_card_001 -->
## Business Silver Rewards Card: Getting Started and Eligibility Requirements

## Eligibility requirements
- Minimum personal credit score (FICO): $700
- Established businesses may qualify based on a Dun & Bradstreet PAYDEX of at least 47; newer businesses may be considered with strong personal credit

## Credit limits
- Approved credit limits generally range from $17,500 to $112,500, subject to credit review and business financials

## Pricing you should expect at approval
- Annual fee: $122.50
- First-year promotional annual fee for new customers: 0
- APR on carried balances: 18.99%

## How to get started
- Prepare your business information: legal name, address, formation details, employer identifiers, ownership structure, and estimated annual revenue
- Be ready to authorize a personal credit pull and, if applicable, provide business credit information
- Submit your application with accurate contact details so we can request any supporting documentation promptly
- After approval, set up account access, add authorized users, and configure payment preferences

## Tips to strengthen your application
- Maintain a personal credit profile at or above $700 and keep utilization low prior to applying
- If your business has a PAYDEX score, ensure vendor payment histories are up to date to support at least 47
- Have recent financial documentation available if requested, such as bank statements or accountant-prepared records

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_002.json; id: doc_business_credit_cards_business_silver_rewards_card_002 -->
## Business Silver Rewards Card: How to Earn 10% Back on Travel and Software Purchases

## Earning rates
- Earn 10.0% cash back on eligible travel and software purchases
- Earn 1.0% cash back on all other purchases

## Making sure your purchase qualifies
- The merchant must process the transaction under a travel or software-related merchant category
- Online purchases should be billed by the service provider itself or an authorized platform categorized as travel or software
- If a merchant sells multiple categories of goods or services, your charge must be coded under a qualifying category to receive 10.0%

## Best practices
- Use this card for airfare, lodging, car rentals, transit, and other travel booked directly with providers or recognized travel agencies
- Use this card to pay recurring SaaS subscriptions and cloud-based software billed by software providers
- Keep receipts and confirmations in case a merchant’s category coding needs review

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_003.json; id: doc_business_credit_cards_business_silver_rewards_card_003 -->
## Business Silver Rewards Card: Which Travel Purchases Qualify for 10% Cash Back?

## Eligible travel categories for 10.0%
- Airlines and air carriers
- Hotels, motels, and other lodging providers
- Car rental agencies
- Rideshare, limousine, and taxi services
- Passenger rail, intercity buses, and ferry operators
- Parking facilities and services coded as travel-related
- Toll payments processed by travel or transportation entities
- Travel agencies and online travel platforms categorized as travel

## Tips to ensure proper classification
- Book directly with travel providers or reputable travel agencies so the charge carries a travel merchant category
- If a charge appears misclassified on your statement, contact support with your receipt so the merchant category can be reviewed
- Split purchases may post in separate categories; only the portion coded as travel will earn 10.0%

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_004.json; id: doc_business_credit_cards_business_silver_rewards_card_004 -->
## Business Silver Rewards Card: Software and SaaS Spending - Qualifying Categories

## Software categories that typically qualify for 10.0%
- SaaS platforms for productivity, collaboration, videoconferencing, and office suites
- CRM, ERP, accounting, and project management subscriptions
- Cloud infrastructure and developer-focused tools billed as software services
- Cybersecurity, endpoint protection, and identity management subscriptions
- Marketing automation, analytics, and content management platforms

## How to ensure your software purchase qualifies
- Pay the software provider directly or via its official billing portal, ensuring the charge is coded under a software-related merchant category
- Review your statements for merchant category descriptions to confirm software classification
- If a vendor sells both services and physical goods, only the portion coded as software will earn the 10.0% rate

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_005.json; id: doc_business_credit_cards_business_silver_rewards_card_005 -->
## Business Silver Rewards Card: Exceptions and Exclusions

## Important exclusions
The following specific merchants do NOT earn the 10.0% bonus rate and instead earn the standard 1.0% rate:

**Corporate Expense Platform Merchants (Travel Exclusion):**
- Concur
- SAP Concur
- Expensify
- Navan

**Hardware/Electronics Merchants (Software Exclusion):**
- Apple
- Microsoft
- Dell

**Gaming Subscription Merchants (Software Exclusion):**
- Xbox Game Pass
- PlayStation Plus
- Nintendo Switch Online

**Online Learning Platform Merchants (Software Exclusion):**
- Coursera
- Udemy
- LinkedIn Learning
- Skillshare
- Pluralsight

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_006.json; id: doc_business_credit_cards_business_silver_rewards_card_006 -->
## Business Silver Rewards Card: Understanding Your Included Travel Insurance Coverage

## What your travel insurance can cover
- Coverage is available for eligible trips purchased with your card, up to $15,000 per trip
- Covered events may include certain trip interruptions, cancellations, delays, or baggage issues when they meet policy criteria
- Benefits apply as secondary or primary depending on the policy terms and other available coverage

## Coverage limits and documentation
- The maximum payable amount per trip is $15,000, subject to policy terms, conditions, and exclusions
- Claims require proof of payment with your card and supporting documentation such as itineraries, receipts, confirmations, and official reports when applicable

## Practical guidance
- Keep all travel confirmations and receipts in a single place
- Retain correspondence from carriers regarding delays or cancellations
- Report incidents as soon as possible and follow the claim instructions provided by the administrator

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_007.json; id: doc_business_credit_cards_business_silver_rewards_card_007 -->
## Business Silver Rewards Card: How to File a Travel Insurance Claim

## Before you begin
- Confirm the trip was charged to your card and that the event is covered under the policy
- Collect documentation such as itineraries, receipts, carrier notices, medical reports (if applicable), and proof of out-of-pocket expenses

## Submit your claim
- Contact the travel insurance claims administrator and request the appropriate claim form for your situation
- Provide a clear description of the event and attach all supporting documents
- Keep copies of everything you submit and monitor communications for any additional information requests

## Claim review and reimbursement
- Approved claims are paid up to $15,000 per trip, consistent with policy limits and exclusions
- If additional details are needed, respond promptly to avoid delays
- Once processed, you will receive confirmation of the outcome and any approved reimbursement method

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_008.json; id: doc_business_credit_cards_business_silver_rewards_card_008 -->
## Business Silver Rewards Card: Purchase Protection Benefits Explained

## What’s covered
- Eligible items purchased with your card may be protected against eligible theft or damage occurring within 90 days of the purchase date
- The maximum reimbursement per covered claim is $7,500, subject to terms, conditions, and exclusions

## How to use the benefit
- Retain your purchase receipt and proof of payment with your card
- If an incident occurs, document the circumstances and preserve any relevant reports or repair estimates
- File your claim with supporting documentation so eligibility and benefit amounts can be assessed

## Helpful tips
- Review your statements to match item details to claim documentation
- For high-value items up to $7,500, store serial numbers and photos to streamline verification
- If a merchant offers a replacement or repair, follow those steps and include any paperwork in your claim submission

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_009.json; id: doc_business_credit_cards_business_silver_rewards_card_009 -->
## Business Silver Rewards Card: Annual Fee and Fee Waiver Options

## Standard annual fee
- The standard annual fee for card membership is $122.50

## First-year fee waiver for new customers
- New customers receive a first-year annual fee of 0
- After the first year, the annual fee returns to $122.50 for subsequent years

## How to confirm your fee status
- Check your cardholder agreement and the disclosures presented at approval
- Review your first statement to verify that the fee reflects 0 if you qualified as a new customer
- If you have questions about eligibility or billing, contact support with your account details

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_010.json; id: doc_business_credit_cards_business_silver_rewards_card_010 -->
## Business Silver Rewards Card: Maximizing Rewards on Business Travel and Tech Expenses

## Concentrate spend in high-earning categories
- Route eligible travel and software transactions to this card to earn 10.0%
- Use this card for other purchases when convenient to earn 1.0%

## Leverage credits and minimize fees
- Apply your available annual travel credits of up to 50 toward eligible travel purchases when applicable
- For international trips, consider the foreign transaction fee of 1.5% when deciding which card to use abroad

## Equip your team strategically
- Issue employee cards to distribute purchasing power across your organization, up to 17 cards
- Assign each card to the employee or department most likely to incur travel or software charges to capture 10.0%

## Verify merchant category coding
- Confirm that vendors bill under travel or software-related categories before large purchases
- If a charge appears misclassified, request a review so the correct earning rate can be applied

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_011.json; id: doc_business_credit_cards_business_silver_rewards_card_011 -->
## Business Silver Rewards Card: New Customer First Year Fee Waiver

## Offer terms
- New customers who open an account during the promotional window receive a first-year annual fee of 0
- After the first year, the standard annual fee of $122.50 applies

## Promotional window
- Start date: 2025-11-15
- End date: 2026-01-15

## How to qualify
- Open your account within the promotional window and meet new customer eligibility criteria
- The fee waiver is applied to the first year of card membership at 0

## Verifying the waiver
- Review your cardholder agreement and first statement for confirmation of the waived fee
- If the statement does not reflect 0, contact support so your account can be reviewed for promotional eligibility

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_012.json; id: doc_business_credit_cards_business_silver_rewards_card_012 -->
## Business Silver Rewards Card: Double Cash Back Promo

## Limited-time offer: double your cash back
New Business Silver Rewards Card customers can earn 2x cash back on all purchases for the first 6 months after opening their account.

## How it works
- Travel and software purchases that normally earn 10.0% are multiplied by 2 during the promotional period
- Other purchases that normally earn 1.0% are multiplied by 2 during the promotional period
- The increased rewards rate is automatically applied to qualifying transactions; no separate enrollment is required

## Promo period
- Start date: 2024-11-14
- End date: 2025-11-14

## Important details
- The 6-month window begins on your account opening date, not the promotional start date
- You must open your account during the promotional period to qualify
- Merchant category exclusions continue to apply (see Exceptions and Exclusions)
- Cash back is credited to your account at the end of each billing cycle consistent with program rules

---

<!-- source: documents/doc_business_credit_cards_business_silver_rewards_card_013.json; id: doc_business_credit_cards_business_silver_rewards_card_013 -->
## Business Silver Rewards Card: Referral Program - Earn Rewards for Referring Businesses

## What you can earn
- Earn $100 for each successful referral that is approved and meets the qualifying spend requirement
- You can earn up to 10 referral bonuses per calendar year

## Qualifying spend requirement
- The referred business must spend at least $3,000 within 90 days of account opening for you to receive the bonus

## How to refer
- Share a referral through the official referral channel so applications are tracked correctly
- Ensure the referred business uses your referral details when applying

## Tracking and payout
- After the referred business is approved and completes the qualifying spend, your $100 bonus will be processed according to program rules
- If a referral does not appear, contact support with the referred business name and application date so it can be investigated

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_001.json; id: doc_business_credit_cards_green_rewards_card_001 -->
## Green Rewards Card: Apply for a Sustainable Business Credit Card

## Eligibility
- Personal credit: You should meet a minimum FICO threshold of $690.
- Business credit: Established businesses are evaluated using a PAYDEX threshold of 42 in addition to personal credit history.
- Newer businesses: If you have limited business credit history, your personal profile can support your application.

## Costs and Rates
| Cost or Rate | Amount |
| --- | --- |
| Annual fee | $100.00 |
| Purchase APR | 19.99% |
| Foreign transaction fee | 1.0% |

## Credit Limits
- Approved credit lines are assigned within a range from $14,000 to $75,000.
- Your limit is determined by factors such as revenue consistency, existing obligations, and overall credit profile.

## Employee Cards
- You can issue up to 15 employee cards to team members.
- Set category-level controls, customize spending rules, and monitor transactions in real time.

## What You Need to Apply
- Business legal name and structure, tax identification, and operating address
- Beneficial owner and authorized officer details
- Recent business financial information and estimated monthly card spend
- Agreement to a personal guaranty where applicable

## How to Apply
- Complete the application in your online banking portal.
- Provide business and owner details, upload requested documents, and review disclosures.
- Submit your application for credit review. You will be notified when a decision is reached.

## After You Submit
- If approved, activate your card and set controls for any employee cards.
- Review your assigned limit and applicable pricing, including $100.00, 19.99%, and 1.0%.
- Add the card to your digital wallet and configure expense categories for smoother reconciliation.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_002.json; id: doc_business_credit_cards_green_rewards_card_002 -->
## Green Rewards Card: How the Sustainability Tracker Works

## Overview of Data Flow
- Transaction categorization: Card purchases are automatically classified by merchant category and spend type.
- Impact mapping: Eligible categories map to emissions factors to estimate your footprint, then apply offsets.

## Offset Mechanics
- For every dollar you spend, the tracker applies an automatic offset of $0.06 pounds of CO₂.
- Offsets are tallied continuously and displayed in your environmental dashboard.

## Reporting Cadence
- Sustainability and carbon reports are compiled on a monthly basis.
- Each report aggregates categorized spend, estimated emissions, and total offsets applied.

## What You Will See in the Tracker
- Real-time spend segmentation by category and by cardholder
- Estimated emissions generated versus offsets applied using $0.06
- Net impact summaries aligned to your monthly reporting period

## Data Quality and Adjustments
- Returns and refunds are netted against the reporting period in which they post.
- If a merchant reclassifies, category updates flow through to your next monthly report.

## Tips for Accurate Tracking
- Assign clear categories to recurring vendors so future transactions auto-map.
- Encourage consistent receipt tagging to improve activity-level reporting.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_003.json; id: doc_business_credit_cards_green_rewards_card_003 -->
## Green Rewards Card: Understanding Your Carbon Footprint Report

## Report Structure
- Summary page: High-level view of total categorized spend, estimated emissions, and total offsets applied.
- Category analysis: Emissions estimates by spending category with variance highlights period over period.
- Offset details: A breakdown of offsets accrued using the per-dollar rate of $0.06.
- Net impact: Your emissions minus applied offsets for the reporting window.

## Reporting Cadence
- Reports are delivered on a monthly basis. Each report covers activity that posted in that period.

## How Offsets Are Calculated
- Formula: Eligible spend multiplied by $0.06 yields pounds of CO₂ offset.
- Returns and credits: These reduce eligible spend and therefore reduce calculated offsets in the period they post.

## Reconciling to Your Transactions
- Match the total eligible spend reported to your card ledger for the same monthly period.
- Review category mappings for large vendors to ensure the appropriate emissions factors were applied.

## Interpreting Trends
- Use the category analysis to identify high-impact spend areas.
- Compare net impact across consecutive monthly reports to assess progress.

## Exporting and Sharing
- Export the report for internal review, sustainability disclosures, or stakeholder updates.
- Keep the exported file with your accounting records so that your emissions narrative and financials remain aligned.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_004.json; id: doc_business_credit_cards_green_rewards_card_004 -->
## Green Rewards Card: Earning Rewards on Eco-Friendly Purchases

## Cash Back Earning Rates
| Purchase Type | Cash Back Rate |
| --- | --- |
| Sustainable/eco-friendly merchants | 3.0% |
| Other purchases | 1.0% |

## How Rewards Accrue
- Rewards are tracked per transaction and consolidate at the account level.
- Purchases at qualifying sustainable merchants earn 3.0%, while all other eligible purchases earn 1.0%.

## Eligible Purchases
- Most goods and services purchased from merchants that process through standard networks
- Online and in-person transactions that clear under eligible merchant categories

## Ineligible Purchases
- Cash equivalents, balance transfers, and certain fees do not earn rewards.
- Reversed or refunded transactions forfeit associated rewards in the period the adjustment posts.

## Managing and Viewing Rewards
- Track rewards by merchant category and by cardholder in your rewards dashboard.
- Use category filters to confirm which transactions qualified for 3.0%.

## Tips for Maximizing Earnings
- Set default categories for frequent eco-friendly vendors.
- Encourage team members to use the card at qualifying sustainable merchants whenever applicable.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_005.json; id: doc_business_credit_cards_green_rewards_card_005 -->
## Green Rewards Card: Which Merchants Are Considered Sustainable?

## How Merchant Eligibility Is Determined
- Eligibility is based on merchant classification, environmental certifications, and program criteria.
- Merchants aligned with sustainable goods, services, or infrastructure are generally considered.

## Examples of Eligible Merchant Types
- Renewable energy providers and clean energy marketplaces
- Public transit agencies and shared mobility platforms
- Electric vehicle charging networks
- Certified green hotels and eco-certified lodging providers
- Sustainable office supplies and recycled materials vendors
- Waste reduction, recycling, and circular economy services
- Carbon offset and climate project organizations
- Sustainable logistics and low-emissions shipping providers
- Community solar and energy efficiency services

## Non-Qualifying or Mixed-Category Merchants
- General merchandise retailers without clear sustainable classifications
- Marketplace transactions where the end merchant category cannot be verified
- Cash equivalents and funding transactions, which do not qualify

## Verifying Merchant Qualification
- Review the merchant category in your transaction details.
- Check for sustainability badges in your transaction feed where available.

## Rewards Reminder
- Purchases at qualifying sustainable merchants earn 3.0% cash back when processed under eligible categories.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_006.json; id: doc_business_credit_cards_green_rewards_card_006 -->
## Green Rewards Card: Carbon Offset Programs and Options

## Automatic Offset on Spend
- Your card applies an offset of $0.06 pounds of CO₂ for each dollar spent.
- Offsets appear in your environmental dashboard and in the period report once transactions clear.

## Tree-Planting Option
- A tree is planted for each threshold of spend equal to $3,000.
- Calculation method: Eligible spend divided by $3,000 determines planted trees; partial progress accrues toward the next tree.

## Selecting or Adjusting Programs
- In your sustainability settings, choose whether to allocate all offsets to carbon projects, tree planting, or a blend.
- You can update selections at any time; changes apply to spend that posts after your update.

## Project Transparency
- Review summaries for active projects, including region, project type, and verification standards.
- Access certificates or attestations corresponding to reported offsets for inclusion in your records.

## Best Practices
- Align your chosen programs with your internal sustainability objectives.
- Use the per-dollar rate of $0.06 and the tree threshold of $3,000 to plan targeted initiatives.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_007.json; id: doc_business_credit_cards_green_rewards_card_007 -->
## Green Rewards Card: Viewing Your Monthly Environmental Impact Dashboard

## Accessing the Dashboard
- Open your account and navigate to the Environmental Impact section.
- Choose the reporting view aligned with your monthly cadence.

## What Appears on the Dashboard
- Emissions overview: Estimated emissions by category with visual breakdowns.
- Offsets applied: Running total computed using $0.06.
- Tree progress: A progress indicator that advances with eligible spend against $3,000.
- Net impact: Emissions minus offsets for the selected period.

## Filters and Views
- Filter by merchant category or cardholder to isolate specific drivers of impact.
- Toggle views to compare current activity against previous periods on the same monthly cycle.

## Exports
- Download a summary suitable for stakeholder updates.
- Export detail to support internal analysis and reconciliation.

## Troubleshooting Display Issues
- If a purchase is not reflected, wait for the transaction to clear.
- Confirm that the merchant category aligns with your sustainability mapping.
- Revisit settings to ensure your view matches your monthly preference.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_008.json; id: doc_business_credit_cards_green_rewards_card_008 -->
## Green Rewards Card: Carbon Reporting for Business Accounting

## Reporting Cadence
- Carbon and sustainability reports are produced on a monthly schedule for consistent accounting alignment.

## Exporting Reports
- Export a summary for executive reporting and a detailed file for accounting.
- Include the export within your month-end or quarter-end close checklist based on your monthly cycle.

## Reconciling to the General Ledger
- Map category-level emissions and offsets to designated ledger accounts.
- Use transaction-level detail to substantiate journal entries for sustainability initiatives.

## Audit Readiness
- Retain exported reports alongside supporting documentation to evidence your methodology and controls.
- Ensure internal policies describe how you use reported offsets in corporate disclosures.

## Integration Tips
- Align your expense categories to sustainability mappings for predictable reporting.
- Establish a workflow to review and approve the monthly file before posting entries.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_009.json; id: doc_business_credit_cards_green_rewards_card_009 -->
## Green Rewards Card: Setting Sustainability Goals for Your Business

## Choose Your Goal Framework
- Offset-based goals: Target a specific level of CO₂ offset using the per-dollar offset rate of $0.06.
- Tree-based goals: Target the number of trees to be planted using the spend threshold of $3,000.

## Building an Offset Goal
- Determine the emissions you want to counterbalance.
- Translate the target into required card spend using $0.06 as your conversion factor.
- Track progress in your dashboard and adjust category strategies as needed.

## Building a Tree-Planting Goal
- Decide on a tree count target for the period.
- Convert that objective into a spend target using $3,000.
- Monitor progress and prioritize categories most aligned with your sustainability strategy.

## Execution Checklist
- Configure category mappings that reflect your operational realities.
- Periodically review results and refine goals based on observed trends.
- Share progress with stakeholders to maintain accountability.

---

<!-- source: documents/doc_business_credit_cards_green_rewards_card_010.json; id: doc_business_credit_cards_green_rewards_card_010 -->
## Green Rewards Card: Referral Program - Earn Rewards for Referring Businesses

## How the Referral Program Works
- Share your referral link with a business contact.
- When a referred business is approved and meets the qualifying spend, you earn 75.

## Earning Limits and Timing
- You can earn up to 7 referral bonuses per calendar year.
- The referred business must spend at least $2,250 within 90 days from account opening to qualify your bonus.
- Bonuses are credited after verification that the qualifying criteria have been met.

## Qualifying Criteria
- The referred business must apply through your unique referral link.
- The application must be approved and the account must remain in good standing through the verification date.
- Qualifying purchases exclude cash equivalents, certain fees, and returned transactions.

## Tracking Your Referrals
- View referral status in your rewards section, including approval state and qualifying spend progress.
- You will be notified when a referral meets $2,250 within 90 days and your 75 is pending.

## Tips for Successful Referrals
- Share how the card’s sustainability features align with common business goals.
- Encourage referrals to complete required steps promptly so their spend can count toward the qualification window.

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_001.json; id: doc_business_credit_cards_silver_zoom_card_001 -->
## Silver Zoom Card: Designed for Transportation and Logistics Businesses

## Who this card is built for
- Established transportation and logistics operators that can meet both personal and business credit criteria
- Review focuses on a combination of your personal credit profile at or above $680 and a business credit profile at or above 57

## Fuel and rewards structure tailored to fleets
- Receive a recurring fuel price reduction of 10.0% at participating stations
- Earn elevated rewards on sector-specific spend at 3.0%
- Earn a flat rate on all other eligible purchases at 1.0%

## Pricing and promotional highlights
- Annual membership is $74.50
- New customer fuel financing promotion: an APR of 0% on fuel purchases for the first year, subject to eligibility and timing rules

## Why this mix matters for logistics
- The combination of 10.0% off at the pump and ongoing rewards helps reduce total cost per mile
- Dual-credit evaluation using $680 and 57 supports approval decisions designed for established operators

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_002.json; id: doc_business_credit_cards_silver_zoom_card_002 -->
## Silver Zoom Card: How to Get Fuel Discounts at Participating Stations

## Confirm participation before you fuel
- Check that the station belongs to one of the 10 participating fuel networks
- Look for participation indicators at the pump or register, or verify within your account tools

## Using your card at the pump or inside
- Present your card at payment and ensure the merchant is processing the transaction under a participating fuel category
- Keep the receipt in case you need to reconcile discounts later

## How the discount is applied
- Eligible transactions receive a price reduction or statement adjustment equal to 10.0% of the fuel subtotal when processed by a participating location
- If the reduction does not appear immediately, it may post as an adjustment after the transaction settles

## Tips to ensure consistent savings
- Favor stations within the 10 supported networks on regular routes
- If a location appears out of network, choose a nearby participating station to receive the full 10.0% benefit

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_003.json; id: doc_business_credit_cards_silver_zoom_card_003 -->
## Silver Zoom Card: Which Gas Stations and Fuel Networks Are Included?

## Program coverage
- The fuel discount program spans 10 national and regional fuel networks
- Each participating station within these networks is eligible for the discount when transactions are processed under supported fuel categories

## How to verify a station
- Look for in-network signage or prompts indicating program acceptance
- Confirm participation in your account tools before fueling at unfamiliar locations

## Discount availability at included stations
- At participating sites, eligible fuel purchases qualify for a reduction equal to 10.0%
- Non-participating locations do not receive the network-based reduction

## Keeping your list current
- Network participation can change. Recheck a station's status periodically, especially along new routes

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_004.json; id: doc_business_credit_cards_silver_zoom_card_004 -->
## Silver Zoom Card: Tracking and Maximizing Your Fuel Savings

## Track your savings
- Review transaction details to see discounts taken at 10.0% and rewards accruals on eligible transportation categories at 3.0%
- Filter statements by merchant category and fuel tags to isolate qualifying activity
- Export transaction data for route-level or vehicle-level analysis

## Simple ways to quantify impact
- Discounted fuel savings can be approximated as: fuel subtotal multiplied by 10.0% at participating locations
- Rewards on eligible transportation and logistics expenses accrue at 3.0%

## Maximize the benefit
- Prioritize in-network stations to capture the 10.0% reduction consistently
- Concentrate eligible spend under transportation and logistics categories to earn 3.0%
- Schedule fueling at participating stations along planned routes to avoid out-of-network purchases

## Reconcile and validate
- Match receipts to statement entries where the 10.0% discount and rewards appear as separate line items
- Flag any transactions that did not receive the expected reduction for follow‑up

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_005.json; id: doc_business_credit_cards_silver_zoom_card_005 -->
## Silver Zoom Card: Adding Fleet Drivers to Your Account

## Before you add drivers
- Confirm how many employee cards you need and ensure the total requested is within the account cap of 60

## How to add driver cards
- Open your account management portal and navigate to the user or card management section
- Add a driver by entering their name and contact details, then submit the request for an additional card
- Assign role permissions appropriate to the driver’s responsibilities
- Monitor the card’s activation status and confirm receipt with the driver

## Best practices
- Maintain an active roster and promptly deactivate cards for drivers who no longer need access
- Separate dispatch and fueling roles if different employees handle purchases
- Review card issuance regularly to remain within the limit of 60

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_006.json; id: doc_business_credit_cards_silver_zoom_card_006 -->
## Silver Zoom Card: Setting Spending Limits for Driver Cards

## What you can control
- Set a daily cap per card up to $1,250 to manage fueling and incidental expenses
- Apply limits consistently across as many as 60 issued under your account

## How to set limits
- Go to the card controls section for the selected driver card
- Enable daily spending controls and set the threshold at or below $1,250
- Choose whether the limit applies to all purchases or only to specific categories such as fuel
- Save and confirm the settings, then notify the driver of the available daily budget

## Ongoing management
- Adjust limits based on route distance, vehicle type, and current fuel pricing trends
- Temporarily raise or lower the threshold for unusual routes, then restore the standard limit afterwards
- Review declines associated with limit controls and refine thresholds as needed

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_007.json; id: doc_business_credit_cards_silver_zoom_card_007 -->
## Silver Zoom Card: Fuel Purchase Reporting and Analytics

## Views that matter
- A fuel summary view highlights total fuel spend and reductions applied at 10.0%
- Category earnings reports display rewards accrued on eligible transportation and logistics expenses at 3.0%

## Key fields to review
- Discount rate field: confirms application of 10.0% to eligible fuel transactions
- Category rate field: confirms earning at 3.0% for qualifying spend
- Merchant and station identifiers: help you confirm in-network activity and compare station-level pricing

## How to analyze
- Filter by merchant category and participating network to isolate transactions with the 10.0% reduction
- Export to your accounting system to reconcile reductions and rewards against route plans
- Use variance checks to spot out-of-network fueling where the expected discount did not apply

## Reporting hygiene
- Tag transactions with vehicle or route identifiers for clearer allocation
- Periodically audit a sample of receipts against reported discounts and rewards

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_008.json; id: doc_business_credit_cards_silver_zoom_card_008 -->
## Silver Zoom Card: Eligibility Requirements for Logistics Businesses

## Credit profile requirements
- Personal credit is evaluated and must be at or above $680 as a secondary approval factor
- Business credit is evaluated and must be at or above 57 on the PAYDEX scale for logistics business approval

## Credit limits
- Approved accounts receive a credit line within a range that starts at $22,500 and can extend up to $175,000 based on underwriting

## Cost of credit and membership
- Carried balances accrue interest at 20.99%
- Annual membership fee is $74.50

## Additional considerations
- Meeting the minimum criteria of $680 and 57 does not guarantee approval
- Underwriting may consider business tenure, industry stability, and current financial performance
- Ensure all application details are accurate and complete to avoid delays

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_009.json; id: doc_business_credit_cards_silver_zoom_card_009 -->
## Silver Zoom Card: Managing Multiple Vehicle Expenses

## Structure your fleet spending
- Issue driver cards to team members who need purchasing authority, up to a total of 60 under your account
- Assign cards to specific vehicles or routes for clearer allocation and reconciliation

## Control daily exposure
- Set a per‑driver daily spending cap at or below $1,250 to match expected fueling needs
- Use category controls to ensure the cap applies primarily to fuel and approved logistics expenses

## International purchases
- For fueling outside your home country, transactions are subject to a foreign transaction fee of 2.5%
- Plan routes and budgets with this fee in mind when operating internationally

## Reconciliation workflow
- Tag purchases by vehicle or route to streamline cost-per-mile analysis
- Review exceptions where spend nears or exceeds the $1,250 threshold and adjust controls if necessary

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_010.json; id: doc_business_credit_cards_silver_zoom_card_010 -->
## Silver Zoom Card: New Customer Promo - 0% APR on Fuel Purchases

## What the promotion offers
- An introductory APR of 0% on fuel purchases for the first year for new customers who qualify under the promotional window

## Promotional window
- Accounts opened within 2025-09-15 through 2025-12-31 are eligible, subject to approval and program rules

## After the promotional period
- Once the promotional fuel period ends, new fuel purchases and any remaining promotional balances accrue interest at your standard rate of 20.99% when carried

## How to make the most of it
- Channel fuel spend to participating stations during the promotional period to pair the financing benefit with eligible fuel savings
- Continue to make at least the minimum required payments by each statement due date to keep the promotional terms in effect

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_011.json; id: doc_business_credit_cards_silver_zoom_card_011 -->
## Silver Zoom Card: Referral Program - Earn Rewards for Referring Logistics Businesses

## How the referral program works
- Earn a referral bonus of $150 for each referred logistics business that is approved and meets the qualifying spend requirement
- Bonuses are capped at 10 per calendar year

## Qualifying activity for your referral
- The referred business must complete purchases totaling $7,500 within 90 days of account opening
- Only one referrer is credited per approved account

## Program timing
- No new referrals are accepted after 2025-10-01

## How to refer
- Share your referral link or submit the referral through your account portal before the referred business applies
- Ensure the referred business uses your link or is otherwise properly attributed during application
- Track referral status within your account until the qualifying spend threshold of $7,500 is met

## Payout details
- Bonuses are typically issued to the referrer after the referred business satisfies the $7,500 requirement within 90 days
- If the referred business returns purchases or does not meet the requirement, no bonus is issued

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_012.json; id: doc_business_credit_cards_silver_zoom_card_012 -->
## Silver Zoom Card: Triple Cash Back Promo - Terms and Conditions

## Eligibility and claim window
- You must claim the promotion within the window starting 2024-01-01 and ending 2025-12-31
- Claims outside this period are not eligible

## Promo duration and scope
- The triple cash back earning period lasts 9 months from account opening once properly claimed
- The multiplier applies only during the defined promo duration

## How the multiplier applies
- Transportation and logistics category purchases earn 3 × 3.0% during the promo period
- All other eligible purchases earn 3 × 1.0% during the promo period

## Important limitations
- The multiplier applies to standard rates only and does not stack with other overlapping category accelerators beyond the defined 3
- Returns or credits reduce promotional earnings accordingly
- If the promo is not claimed within 2024-01-01 to 2025-12-31, no retroactive adjustments are made

## End of promotion
- After 9 months, earnings revert to the standard rates of 3.0% and 1.0%

---

<!-- source: documents/doc_business_credit_cards_silver_zoom_card_013.json; id: doc_business_credit_cards_silver_zoom_card_013 -->
## Silver Zoom Card: How to Claim Your Triple Cash Back Promo

## Before you start
- Confirm that you are within the eligible claim dates of 2024-01-01 through 2025-12-31
- Ensure your account is open and in good standing

## Claim and activation
- Open your account portal and navigate to promotional offers
- Select the triple cash back offer and confirm your acceptance within the claim window
- Watch for an on‑screen or email confirmation that the offer is active

## After you claim
- Your promotional earning period runs for 9 months from account opening
- During the promo period, your earnings reflect a multiplier of 3
- Monitor your statements to verify promotional earnings are posting correctly

## If you miss the window
- Claims submitted after 2025-12-31 are not eligible for activation
- You can continue earning at your standard rates if the promo is not activated in time

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_001.json; id: doc_business_credit_cards_virtual_card_management_001 -->
## Virtual Card Management: Creating Instant Virtual Cards for Your Team

## Before you start
- Confirm capacity: you can maintain up to $275 active virtual cards at once.
- Organize your structure: create up to 30 team groups to align cards with departments or projects.

## Create an instant virtual card
1. Go to the Virtual Cards page and select **Create Virtual Card**.
2. Choose the **Team/Department** to associate the card with (or create a new team group if needed).
3. Enter the **card nickname**, set any initial card parameters (e.g., purpose, spending scope), and assign a card owner.
4. Select **Issue**. The card is ready to use within 5 seconds.

### What happens after issuance
- The new card appears in your team’s card list immediately after the 5-second provisioning completes.
- Share the card details with authorized team members using your organization’s secure communication practices.

## Assigning cards across teams
- Use consistent naming conventions so each card clearly maps to its team.
- Balance card counts across departments to stay within the $275 limit.
- If you are scaling quickly, plan your card allocation per department in advance, keeping the limit of 30 groups in mind.

## Tips for smooth onboarding
- Pre-create team groups so admins can issue cards without delay.
- Maintain an internal request workflow so team leads can request and receive virtual cards within 5 seconds when needed.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_002.json; id: doc_business_credit_cards_virtual_card_management_002 -->
## Virtual Card Management: How to Issue a Virtual Card in Seconds

## Streamlined issuance workflow
1. Open the **Virtual Cards** section and click **Issue New Card**.
2. Select the **Team** or user who will manage the card.
3. Add a **nickname** and intended use (e.g., vendor, subscription, event).
4. Choose usage type:
   - If Yes, select **Single-use** for a one-time payment.
   - Otherwise, proceed with a standard multi-use card.
5. Review and click **Issue**.

### Expected timing
- Provisioning completes in approximately 5 seconds.
- The card becomes immediately visible in your card list and can be copied for checkout as soon as issuance completes.

## Post-issuance checks
- Verify the card owner and team assignment.
- Confirm that the card appears as **Active** and is usable within 5 seconds of creation.
- For one-off purchases, if Yes, ensure the usage type is set to single-use before sharing the card details.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_003.json; id: doc_business_credit_cards_virtual_card_management_003 -->
## Virtual Card Management: Revoking and Canceling Virtual Cards

## Choosing between revoke and cancel
- **Revoke**: Immediately disables the card, preventing further purchases. Use this for temporary or urgent risk scenarios.
- **Cancel**: Permanently closes the card. Use this when a card is no longer needed (e.g., project completed).

## Revoke a virtual card
1. Locate the card in **Virtual Cards** and open its details.
2. Select **Revoke**.
3. Confirm the action. The card becomes unusable within 3 seconds.

## Cancel a virtual card
1. Open the card details.
2. Select **Cancel** and confirm.
3. The card is permanently closed; any attempted authorization is blocked within 3 seconds.

## Verification and recordkeeping
- After revocation or cancellation, refresh the card list to verify the updated status.
- Document the reason for revocation or cancellation in your internal records for audit tracking.
- If you revoked a card for temporary reasons, you can create a replacement card and distribute new details once the risk subsides.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_004.json; id: doc_business_credit_cards_virtual_card_management_004 -->
## Virtual Card Management: Setting Spending Limits Per Card

## Supported limit range
- You can set per-card limits between 55 and $150,000.

## Set or edit a per-card spending limit
1. Open the card’s **Details** panel.
2. Select **Spending Limit** and enter the desired amount within 55–$150,000.
3. Choose the reset period (e.g., per transaction, daily, or monthly) as appropriate for the card’s purpose.
4. Click **Save**. The new limit takes effect immediately.

## Optional merchant category controls
- If Yes, enable category restrictions and select the specific merchant categories the card is allowed to transact with.
- Review and adjust the category list whenever vendor scopes change to ensure purchases remain compliant.

## Troubleshooting
- If a transaction is declined due to limit settings, compare the attempted amount to the configured limit and remaining balance in the limit cycle.
- For category-related declines, revisit the merchant category list if Yes is enabled and add or remove categories as needed.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_005.json; id: doc_business_credit_cards_virtual_card_management_005 -->
## Virtual Card Management: Team-Based Spending Controls and Limits

## Plan your team structure
- Create team groups aligned with departments, projects, or cost centers. You can maintain up to 30 groups.

## Configure team-based controls
1. Open **Teams & Limits** and select a team group.
2. Set default per-card policies for that team.
3. Define a standard per-card cap up to $150,000, ensuring it matches the team’s expected purchase size.
4. Save the configuration so newly issued cards in this team inherit these defaults.

## Managing exceptions
- For special use cases, override the default limit on individual cards while keeping the team’s baseline policy intact.
- Periodically review each team’s spend profile and adjust the default per-card cap (not to exceed $150,000) to reflect current needs.

## Governance tips
- Use consistent team naming so approvers can quickly verify policy alignment.
- Limit the number of exception overrides to keep reporting and controls simple across all 30 groups.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_006.json; id: doc_business_credit_cards_virtual_card_management_006 -->
## Virtual Card Management: Tracking Virtual Card Purchases by Department

## Organize by department
- Create or confirm your department structure using team groups. You can maintain up to 30 groups.

## Label cards for clear attribution
- Use custom nicknames on cards so transactions are immediately recognizable by vendor, project, or campaign. Support for custom naming: Yes.
- Include department codes or project IDs in the nickname for easier filtering in reports.

## Monitor activity in real time
- Enable real-time spending alerts to keep stakeholders informed as transactions occur: Yes.
- Route alerts to the appropriate departmental approvers to accelerate review and catch anomalies early.

## Run departmental reports
- Filter transactions by team group and card nickname to isolate department-level spend.
- Export departmental summaries for budget reconciliation and variance analysis.
- Use consistent nickname patterns across all 30 groups to standardize reporting.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_007.json; id: doc_business_credit_cards_virtual_card_management_007 -->
## Virtual Card Management: Security Benefits of Virtual Cards

## Key security controls you can apply
- Single-use protection: Generate one-time cards for isolated purchases when appropriate. Availability: Yes.
- Rapid risk response: Revoke or cancel a card within 3 seconds to stop further authorizations.
- Number rotation: Auto-refresh recurring card numbers on a schedule to limit exposure, configurable as monthly.

## How to apply these controls effectively
- For high-risk or untrusted merchants, prefer single-use cards where Yes.
- If a card is suspected to be compromised, revoke it immediately; the block propagates within 3 seconds.
- Align your rotation schedule with vendor billing cycles using monthly to minimize failed payments while maintaining security.

## Ongoing review
- Periodically audit active cards and retire those no longer needed.
- Verify that rotation schedules and revocation procedures are documented for your finance and security teams.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_008.json; id: doc_business_credit_cards_virtual_card_management_008 -->
## Virtual Card Management: Single-Use vs Multi-Use Virtual Cards

## Single-use cards
- Availability: Yes.
- Ideal for one-time purchases, trials, and vendors with limited trust.
- Minimizes risk by invalidating the number after one authorization.

## Multi-use cards
- Designed for ongoing vendor relationships and recurring purchases.
- Enhance security by rotating the number on a schedule set to monthly.
- Best for subscriptions where stable credentials are required but periodic refresh is desirable.

## Choosing the right type
- Use single-use when vendor trust is uncertain or the transaction is unique.
- Use multi-use when continuity is essential, supplemented with scheduled refresh via monthly.

## Practical setup tips
- If Yes, keep a small pool of single-use cards ready for ad-hoc team needs.
- For multi-use cards, document the refresh cadence (e.g., monthly) alongside vendor billing terms to avoid interruptions.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_009.json; id: doc_business_credit_cards_virtual_card_management_009 -->
## Virtual Card Management: Best Practices for Subscription and Vendor Payments

## Create a dedicated card per subscription
- Assign one virtual card per vendor to isolate risk and simplify reconciliation.
- Use clear nicknames to identify the vendor and service tier. Support for custom nicknames: Yes.

## Align number refresh with billing
- Set the card’s refresh cadence to match the vendor’s billing cycle using monthly.
- Update the schedule if the vendor changes its billing frequency to prevent declines.

## Restrict spend to expected categories
- Enable merchant category restrictions to reduce misuse: Yes.
- Review the allowed categories periodically, especially when a vendor expands services.

## Ongoing maintenance
- Periodically audit all subscription cards to confirm active services and correct nicknames using Yes.
- When switching vendors, retain historical records and then refresh or retire the old card according to your chosen monthly strategy.

---

<!-- source: documents/doc_business_credit_cards_virtual_card_management_010.json; id: doc_business_credit_cards_virtual_card_management_010 -->
## Virtual Card Management: Integrating Virtual Cards with Expense Management Tools

## What you can connect
- Integrate with accounting and expense platforms; up to 12 platforms are supported.
- Push real-time transaction updates to downstream tools using alerts: Yes.
- Sync card nicknames so vendor and project labels carry into your expense system: Yes.

## How to set up the integration
1. Open **Integrations** and choose your expense or accounting platform.
2. Authorize the connection and select which virtual card data to sync (transactions, card metadata).
3. Map fields so card nicknames (via Yes) align with your cost centers, projects, or tags.
4. If desired, enable event forwarding so transactions appear in your tool as they occur using Yes.
5. Save and run an initial sync to backfill recent activity.

## Operational tips
- Use standardized nickname conventions to improve matching quality across systems using Yes.
- Validate that alerts forwarded via Yes are routed to the correct users or channels in your expense platform.
- Periodically review your active connections and confirm you are within the supported limit of 12 platforms.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_001.json; id: doc_business_savings_accounts_automatic_sweep_program_001 -->
## Automatic Sweep: How Nightly Fund Transfers Work

## When transfers run
- Your sweep executes at 11:00 PM.
- The program evaluates your checking balance at that time to determine any excess funds.

## How the sweep amount is determined
- The system identifies available excess above your configured target minimum in checking.
- That excess is transferred to your linked savings as a consolidated sweep.

## What happens if funds are needed back
- Reverse sweeps are Yes. When enabled, if your checking balance drops below your target minimum after the nightly sweep, funds can be returned from savings to restore the target, subject to availability.

## Posting order and next-cycle adjustments
- Transactions posted before the sweep run are included in the calculation.
- Items that post after the run are reflected in the next cycle’s evaluation.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_002.json; id: doc_business_savings_accounts_automatic_sweep_program_002 -->
## Automatic Sweep: Setting Up Your Sweep Program

## Review fees and confirm eligibility
- Review and accept the activation fee: $0.00.
- Review and accept the ongoing monthly service fee: $0.00.
- Confirm you have a business savings account available to receive sweep deposits.

## Configure your settings
- Choose the receiving savings account.
- Set your target minimum for checking and your minimum sweep amount to define when and how excess funds move.

## Activate the program
- Submit your configuration and agree to the terms.
- You will receive confirmation once the program is active and ready to begin processing under your settings.

## After activation
- Monitor your account activity to verify that sweeps are occurring according to your configuration.
- You can adjust your settings at any time from the same setup area.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_003.json; id: doc_business_savings_accounts_automatic_sweep_program_003 -->
## Automatic Sweep: Defining Excess Fund Thresholds

## Thresholds you can set
- Target minimum checking balance: $500.
- Minimum sweep amount: 50.

## How these thresholds work together
- If the calculated excess is below 50, no sweep occurs for that cycle.
- If the excess meets or exceeds 50, the program transfers only the portion above $500.

## Tips for selecting values
- Align the target minimum with typical outgoing activity to reduce the need for returns from savings.
- Choose a minimum sweep amount that avoids noise from small fluctuations while still capturing meaningful idle cash.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_004.json; id: doc_business_savings_accounts_automatic_sweep_program_004 -->
## Automatic Sweep: Which Accounts Can Use Automatic Sweeps?

## Eligible savings destinations
- Sweep deposits are supported for Bronze only.

## Selection guidance
- Designate a receiving savings account that matches the eligibility requirement above.
- Accounts other than Bronze only are not eligible to receive sweep deposits.

## Changing the receiving account
- You can update the receiving account to another eligible option at any time; future sweeps will route to the new destination once saved.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_005.json; id: doc_business_savings_accounts_automatic_sweep_program_005 -->
## Automatic Sweep: Timing and Processing of Nightly Transfers

## Execution time
- Sweeps are initiated at 11:00 PM.
- The system evaluates your checking balance at that time and releases the transfer accordingly.

## Processing sequence
- Eligible excess is moved to the designated savings account after the evaluation.
- Posting times can vary by institution; activity will appear once processed.

## Monthly limits
- The program supports up to 60 sweep transfers per month.
- Each completed sweep counts toward this limit.
- After reaching 60, additional sweep activity pauses until the next month.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_006.json; id: doc_business_savings_accounts_automatic_sweep_program_006 -->
## Automatic Sweep: Pausing or Disabling Your Sweep Program

## Pause your sweep program
- Use the program controls to pause sweeps. While paused, no new sweep transfers are initiated.
- Review your agreement to understand how $0.00 applies during a paused state.

## Disable your sweep program
- Disabling turns off sweeps and removes active configurations.
- $0.00 charges cease after the service is disabled and the cancellation is processed.

## Reverse sweep behavior
- When the program is active, reverse sweeps are Yes.
- While paused or disabled, reverse sweeps do not occur.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_007.json; id: doc_business_savings_accounts_automatic_sweep_program_007 -->
## Automatic Sweep: Optimizing Cash Flow with Smart Sweeps

## Choose the right destination
- Select a receiving savings account that is Bronze only to ensure every sweep can complete as configured.

## Configure effective notifications
- Set alerts to trigger when a sweep equals or exceeds $1,000.
- Use alerts to review large movements and verify that transfers align with expected cash activity.

## Practical optimization tips
- Adjust your sweep thresholds to balance liquidity needs with idle cash reduction.
- Revisit settings during seasonal changes in receivables and payables to keep sweeps aligned with current conditions.

---

<!-- source: documents/doc_business_savings_accounts_automatic_sweep_program_008.json; id: doc_business_savings_accounts_automatic_sweep_program_008 -->
## Automatic Sweep: Minimum Balance Requirements and Limits

## Required levels
- Target minimum balance to maintain in checking: $500.
- Minimum amount required to trigger a sweep: 50.

## Monthly transfer limit
- Maximum sweep transfers per month: 60.
- After the program hits 60, sweep activity pauses for the remainder of the month.

## How these rules apply
- If end-of-day excess is below 50, no transfer occurs for that cycle.
- When excess meets or exceeds 50, the program moves only the portion above $500.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_001.json; id: doc_business_savings_accounts_bronze_saver_account_001 -->
## Business Bronze Saver: Complete Guide

## Account Snapshot

- APY: 2.0%
- Monthly maintenance fee: $0.00
- Minimum opening deposit: $0
- Ongoing minimum balance: Not required
- Withdrawals: Generous monthly limits designed for frequent access

## Opening Your Account

1. Start your application online and select Business Bronze Saver.
2. Review and accept the account terms and disclosures.
3. Fund the account with at least $0 (you can open with $0 and add funds anytime).
4. Set your preferred funding source for future deposits and transfers.

Tips:
- If you plan to fund later, set up a reminder so your balance begins earning 2.0% as soon as funds arrive.
- Add authorized users who will help manage deposits and withdrawals.

## Funding and Earning Interest

- You earn 2.0% on your available balance.
- Make deposits via transfer from your business banking source of choice.
- Larger, less frequent deposits generally help you maintain a higher average balance, which increases your total interest earned at the same APY.

Best practices:
- Schedule periodic transfers that match your cash-flow cycle (weekly, biweekly, or monthly).
- Keep funds in the account for as long as possible during the month to maximize interest at 2.0%.

## APY Bonuses with Business Rewards Cards

If you hold an eligible Business Rewards Card, your APY increases by the corresponding bonus. The bonus is added to 2.0%.

- Business Silver Rewards Card: 0.15% (approx. total APY 2.15%)
- Business Gold Rewards Card: 0.35% (approx. total APY 2.35%)
- Business Platinum Rewards Card: 0.65% (approx. total APY 2.65%)

How to apply the bonus:
- Ensure your card is active and in the same business profile as your savings account.
- The APY bonus reflects automatically once eligibility is recognized.

## Managing Withdrawals

- Initiate withdrawals through your online banking transfers.
- Plan multiple smaller withdrawals within the generous monthly limit if you foresee periodic cash needs.
- When moving larger sums, consider consolidating into fewer transfers to stay comfortably within the monthly allowance.
- Schedule withdrawals toward the end of your billing cycle when possible to keep funds earning 2.0% longer.

## Example Earnings

Approximate annual interest if your average balance remains constant:

- $10,000 average balance
  - Base APY 2.0%: about $200/year
  - With Business Silver Rewards Card bonus: about $215/year
  - With Business Gold Rewards Card bonus: about $235/year
  - With Business Platinum Rewards Card bonus: about $265/year

- $25,000 average balance
  - Base APY 2.0%: about $500/year
  - With Business Silver Rewards Card bonus: about $537.50/year
  - With Business Gold Rewards Card bonus: about $587.50/year
  - With Business Platinum Rewards Card bonus: about $662.50/year

These estimates assume the APY remains the same and the balance does not change during the period.

## Common Questions

- Is there a monthly maintenance fee?
  - No. The monthly maintenance fee is $0.00.

- What is the minimum to open the account?
  - $0. You can open now and fund later.

- How do the APY bonuses work with cards?
  - If you hold an eligible Business Rewards Card, your APY increases by the applicable bonus: 0.15%, 0.35%, or 0.65%.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_002.json; id: doc_business_savings_accounts_bronze_saver_account_002 -->
## Bronze Saver Account specifications and requirements

## Specifications
| Item | Details |
| --- | --- |
| Minimum opening deposit | $0 |
| Interest compounding frequency | daily |
| Linked Rho-Bank business checking required | Yes |

## Requirements guidance
- Ensure a linked Rho-Bank business checking account remains active if Yes is required for your setup.
- Confirm your compounding preference is set to daily in your account details.
- Verify the initial funding meets or exceeds $0.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_003.json; id: doc_business_savings_accounts_bronze_saver_account_003 -->
## Why am I being charged a fee on my Bronze Saver Account?

## Common reasons you may see a fee
- Monthly maintenance fee: The Bronze Saver monthly maintenance fee is $0.00. If you see a line item labeled as a maintenance fee, confirm whether it reflects an adjustment or a different service charge.
- Excess withdrawals: If you make more than 12 withdrawals in a statement cycle, an excess withdrawal fee of $3.00 applies to each additional withdrawal.
- Paper statements: If you elect paper statements, a paper statement fee of $3.00 may appear on your statement for that cycle.

## How to confirm the fee type on your statement
- Check the description next to the charge; look for terms such as “Excess withdrawal fee” or “Paper statement fee.”
- Compare the posting date to your recent activity to see which transaction triggered the fee.

## Tips to avoid fees
- Keep withdrawals within 12 per month.
- Enroll in e-statements if you want to avoid the paper statement fee of $3.00.
- Monitor your monthly activity and plan transfers to reduce the chance of triggering excess withdrawal fees.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_004.json; id: doc_business_savings_accounts_bronze_saver_account_004 -->
## Bronze Saver Account: Interest payments and compounding

## How your interest accrues
- Interest compounds on a daily basis, which means your balance is evaluated daily for interest calculation.

## When interest is credited
- Interest is credited to your account on a monthly schedule.

## Your APY
- Your savings earn an APY of 2.0% when funds are held in the account.

## Practical tips
- Keep funds in the account through the end of the period to receive the monthly credit.
- Track interest postings in your statements to confirm the daily accrual and the monthly crediting.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_005.json; id: doc_business_savings_accounts_bronze_saver_account_005 -->
## Bronze Saver Account: Mobile banking and deposit limits

## Mobile check deposit
- You can deposit checks via mobile banking up to a daily total of $2,500.
- If you attempt to submit mobile deposits above $2,500, the app may prevent submission and prompt you to try again later or use another deposit method.

## Transfers from the app
- Outgoing transfers are limited to $5,000 per day.
- If your requested transfer would exceed $5,000, you will be prompted to reduce the amount or split transfers across multiple days.

## Tips for smooth processing
- Submit mobile deposits and transfers early in the day to allow for review and processing.
- Retain check images and confirmations until you see the deposit reflected in your account activity.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_006.json; id: doc_business_savings_accounts_bronze_saver_account_006 -->
## Transferring funds to external banks: Bronze Saver

## ACH transfers
- Standard ACH transfers to external banks typically take 3 business days to complete.
- Same-day ACH availability: No.
- The maximum you can transfer out per day via ACH is $5,000. If a transfer would exceed $5,000, schedule multiple transfers across different days.

## Domestic wire transfers
- Outgoing domestic wires from this account incur a fee of $25.
- Wires are suitable for time-sensitive payments when you need funds delivered more quickly than standard ACH.

## Best practices
- Initiate transfers earlier in the business day to help avoid delays.
- Verify recipient details carefully before submitting to prevent returns or rejections.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_007.json; id: doc_business_savings_accounts_bronze_saver_account_007 -->
## Bronze Saver Account: Adding authorized users to your account

## Access limits
- You can add up to 2 authorized users to your Bronze Saver Account.

## Requirements
- A linked Rho-Bank business checking account is required: Yes. Ensure the linked account remains in good standing before adding users.

## How to add users
- Navigate to your account settings and choose the authorized users option.
- Enter the user’s details, assign the appropriate access permissions, and confirm.
- The user will receive an invitation to set up access.

## Managing access
- Update or revoke user permissions from the same settings area at any time.
- Review user activity regularly to maintain proper controls.

---

<!-- source: documents/doc_business_savings_accounts_bronze_saver_account_008.json; id: doc_business_savings_accounts_bronze_saver_account_008 -->
## Bronze Saver Account: Withdrawal limits explained

## Your monthly limit
- You are allowed up to 12 free withdrawals each month.

## Fees after the limit
- Each withdrawal that exceeds 12 in a month will incur an excess withdrawal fee of $3.00.

## What typically counts as a withdrawal
- Transfers from your savings to external banks via ACH
- Outgoing wire transfers
- Internal transfers from savings to other accounts
- Cash withdrawals initiated against this account

## Tips to avoid excess withdrawal fees
- Consolidate multiple small transfers into fewer withdrawals when appropriate.
- Plan recurring payments to stay within 12 per month.
- Monitor your activity near the end of each statement cycle to avoid unintentional overages.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_001.json; id: doc_business_savings_accounts_diamond_vault_001 -->
## Diamond Vault Account: Complete Guide

## Key rates and requirements

| Item | Value |
| --- | --- |
| Annual Percentage Yield (APY) | 6.5% |
| Minimum balance requirement | $500,000 |
| Monthly maintenance fee | $0.00 |

### Interest earnings
- Your balance earns an APY of 6.5%.
- Interest is credited based on your maintained balance and applicable account terms.

### Minimum balance
- Maintain at least $500,000 in the account to align with the tier’s requirements.
- If your operating needs require temporary dips, consider scheduling incoming transfers to restore your balance promptly.

### Monthly maintenance
- The monthly maintenance fee is $0.00.
- You can confirm current fee status in your account’s fee summary at any time.

### Managing your balance effectively
- Set internal alerts to monitor when your available balance approaches the requirement.
- Coordinate cash movements from your operating account to maintain continuity of earnings at the stated APY.
- Review balance and interest activity regularly to ensure performance aligns with your treasury plan.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_002.json; id: doc_business_savings_accounts_diamond_vault_002 -->
## Diamond Vault Account: Private banking services

## Dedicated private banker access
- Availability: Yes.
- You can engage your dedicated banker for high-touch support, account coordination, and time-sensitive requests.
- Reach out through secure messaging or a direct connection coordinated by your assigned banker.

## Complimentary investment advisory
- Included with your account: Yes.
- Your banker can facilitate introductions to advisory professionals and coordinate document exchange.
- Use advisory consultations for portfolio allocation guidance, liquidity planning, and coordination with your existing treasury strategy.

## Best practices for engagement
- Centralize requests through your banker to prioritize tasks and accelerate outcomes.
- Share context in advance (timelines, counterparties, and objectives) to streamline preparation.
- Maintain a standing cadence with your banker for proactive reviews of your upcoming liquidity and investment needs.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_003.json; id: doc_business_savings_accounts_diamond_vault_003 -->
## Diamond Vault Account: Wire transfers and fees

## Wire transfer fees
- All wire transfer fees waived: Yes.
- Fee waivers apply when you submit wire instructions in accordance with standard security protocols.

## External bank transfers processing
- External bank transfers process in 0 business days.
- Processing is subject to verification and security checks; ensure recipient details are complete and accurate to avoid delays.

## Submission guidance
- Provide full beneficiary information exactly as it appears on the receiving account.
- Include any required reference details to support reconciliation by the recipient.
- Monitor status updates in your transfer activity to confirm posting.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_004.json; id: doc_business_savings_accounts_diamond_vault_004 -->
## Diamond Vault Account: Exclusive events and benefits

## Invitations to exclusive events
- Access status: Yes.
- Expect curated business gatherings focused on strategic finance, market insights, and peer networking.
- Invitations may be limited; respond promptly to secure attendance.

## Partnered estate and succession planning benefits
- Preferred pricing on partner services: 22% discount.
- Use your account credentials when booking to ensure the discount is applied at engagement.
- Coordinate through your banker for introductions to vetted partners aligned with your needs.

## How to redeem benefits
- Request a partner referral from your banker and confirm eligibility.
- Share your account details during scheduling to apply the discount.
- Retain engagement confirmations for your records and reconciliation.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_005.json; id: doc_business_savings_accounts_diamond_vault_005 -->
## Diamond Vault Account: Mobile banking and deposit limits

## Daily limits

| Activity | Limit |
| --- | --- |
| Mobile check deposit (per day) | $100,000 |
| Maximum outbound transfers (per day) | $500,000 |

### How limits apply
- Limits are enforced on a per-day basis across eligible mobile deposits and transfers.
- Mobile deposits over the daily limit should be staged across multiple business days or routed through alternative channels.
- For large outbound movements within policy, consider scheduling multiple transfers within the applicable daily cap.

### Tips for seamless processing
- Endorse checks clearly and capture images in good lighting to reduce rejections.
- Retain physical checks securely until you confirm that funds are available.
- Track your remaining daily capacity before submitting additional deposits or transfers.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_006.json; id: doc_business_savings_accounts_diamond_vault_006 -->
## Diamond Vault Account: Same-day transfers

## Availability
- Same-day ACH transfers enabled: Yes.
- Select the same-day option during submission to prioritize expedited processing where supported.

## Posting and interest treatment
- Interest is compounded daily.
- When same-day ACH posts, the settled amount is reflected in your balance used for interest accrual per the compounding schedule.

## Submission guidance
- Confirm beneficiary routing and account details before sending to avoid exceptions.
- Use clear payment descriptions to aid your internal reconciliation.
- Monitor transaction status for confirmation of posting.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_007.json; id: doc_business_savings_accounts_diamond_vault_007 -->
## Diamond Vault Account: Adding authorized users

## Access capacity
- Maximum number of authorized users: -1.
- This value indicates no cap on the number of users you can authorize for this account tier.

## Adding users
- Assign roles that align with each person’s responsibilities, limiting access to the functions they need.
- Capture approvals through your standard corporate governance workflow before granting access.
- Review permissions immediately after provisioning to confirm accuracy.

## Ongoing governance
- Conduct periodic access audits to remove users who no longer require account privileges.
- Separate initiation and approval duties among distinct users to strengthen internal controls.
- Maintain an access register documenting roles, scopes, and last review dates.

---

<!-- source: documents/doc_business_savings_accounts_diamond_vault_008.json; id: doc_business_savings_accounts_diamond_vault_008 -->
## Diamond Vault Account: Business Credit Card APY Bonuses

## Available APY Bonuses by Card Tier

The following Business Rewards Cards increase your Diamond Vault APY by the indicated percentage points:

| Eligible Business Rewards Card | APY bonus (percentage points) |
| --- | --- |
| Business Silver Rewards Card | 0.3% |
| Business Gold Rewards Card | 0.55% |
| Business Platinum Rewards Card | 0.9% |

## How the APY bonus applies

- The bonus is additive: it is added to your Diamond Vault APY (it is not a multiplier).
- The applicable bonus is determined by the highest eligible Business Rewards Card your business holds.
- The bonus increases the APY used to calculate interest on your Diamond Vault account while you continue to hold the qualifying card.
- If you change card tier (e.g., upgrade or downgrade), the APY bonus adjusts to the new card’s bonus once the change is reflected on your account.
- Only one card-linked APY bonus applies to a Diamond Vault account at a time.

### Bonus amounts by tier
- Business Silver Rewards Card: +0.3%
- Business Gold Rewards Card: +0.55%
- Business Platinum Rewards Card: +0.9%

## Calculating your effective APY

- Formula: Effective APY = Diamond Vault APY + applicable card bonus
- Examples:
  - With a Business Silver Rewards Card: Effective APY = Diamond Vault APY + 0.3%
  - With a Business Gold Rewards Card: Effective APY = Diamond Vault APY + 0.55%
  - With a Business Platinum Rewards Card: Effective APY = Diamond Vault APY + 0.9%

## Activating or updating your bonus

- Ensure your Business Rewards Card is associated with the same business profile as your Diamond Vault account.
- If you obtain, upgrade, or replace a Business Rewards Card, the APY bonus will update to the corresponding tier once the new card is associated with your business profile.
- To verify your active bonus, review your Diamond Vault account details. If the displayed bonus does not match your card tier, contact support for assistance.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_001.json; id: doc_business_savings_accounts_emerald_saver_001 -->
## Emerald Saver Account: Complete Guide

## Key rates and requirements

| Item | Details |
| --- | --- |
| APY on balances | 3.5% |
| Minimum balance to maintain the account | $1,000 |
| Monthly maintenance fee if the minimum is not met | $5.00 |

### Earning interest
- You earn interest at 3.5% on eligible balances while the account is open and in good standing.
- Interest begins accruing once your funds are available and continues as long as the account remains active.

### Meeting the minimum balance
- Keep at least $1,000 in the account to maintain status and avoid the monthly maintenance fee.
- Use balance alerts to help ensure your end‑of‑day balance does not fall below $1,000.

### Monthly maintenance fee
- If the required minimum is not met during the statement period, a fee of $5.00 is charged.
- The fee applies only for periods in which the minimum balance requirement is not satisfied.

### Practical tips
- Schedule internal transfers to arrive before the statement period ends if your balance is trending near $1,000.
- Review pending transactions and holds regularly so your available balance remains above $1,000.
- If you anticipate a temporary dip, plan deposits or sweep funds to restore the balance promptly and avoid the $5.00.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_002.json; id: doc_business_savings_accounts_emerald_saver_002 -->
## Emerald Saver Account: How your savings help the environment

## Where your impact comes from

### Carbon offset contributions
- We direct 10% of the interest you earn to verified carbon offset programs.
- Contributions occur automatically; you do not need to take additional action for the allocation to apply.

### Reforestation support
- For every $10,000 in average monthly balance, we fund tree planting at a rate of 3 trees.
- Planting partners prioritize projects that restore biodiversity and protect critical watersheds.

## Tracking your impact
- Your allocation is calculated from your interest earnings and applied using the 10% rate.
- Tree planting totals for your balances reflect the 3 rate and are aggregated across the period.

## Tips to maximize environmental impact
- Maintain higher average balances to increase tree planting totals based on the 3 rate.
- Keep the account active so ongoing interest can drive continuous allocations at 10%.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_003.json; id: doc_business_savings_accounts_emerald_saver_003 -->
## Emerald Saver vs Green Account (savings): What is the difference?

## Key differences to consider

### Statement delivery
- Emerald Saver requires paperless statements: Yes.
- If you need mailed statements, review the Green Account (savings) terms to confirm its delivery options before choosing.

### Environmental impact reporting cadence
- Emerald Saver provides environmental impact reporting on this schedule: monthly.
- If you prefer a different reporting cadence, compare the Green Account (savings) specification to see how it aligns with your needs.

## Choosing between the two
- Select Emerald Saver when you want mandatory e‑statements and an impact update cadence of monthly.
- If printed statements or a different report timing is essential for your operations, verify the Green Account (savings) details prior to opening.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_004.json; id: doc_business_savings_accounts_emerald_saver_004 -->
## Emerald Saver Account: Boosting your APY with eco-partner products

## How the APY bonus works
- When you maintain an eligible eco-partner relationship, your Emerald Saver APY increases by an additional 0.75%.
- The bonus is added on top of your standard APY while eligibility remains active.

## Qualifying actions
- Open or hold an eligible Business EcoCard or Green Rewards Card under the same business.
- Link the eligible product to your Emerald Saver profile through your online banking settings.
- Keep the eligible product in good standing so the 0.75% bonus remains in effect.

## Activation and timing
- After you link an eligible product, the 0.75% bonus applies prospectively to interest accrual while your eligibility is active.
- If the eligible relationship ends, the APY reverts to the standard rate without the 0.75% addition.

## Troubleshooting
- If the bonus is not displaying, confirm the eligible product is linked and active.
- Re-link the eligible product if account details were updated or the business profile changed.
- Contact support with confirmation that the eligible product is open and in good standing if the 0.75% is still not reflected.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_005.json; id: doc_business_savings_accounts_emerald_saver_005 -->
## Emerald Saver Account: Mobile banking and deposit limits

## Daily mobile deposit limit
- You can deposit up to $7,500 per day using mobile check deposit.
- Deposits that exceed $7,500 should be split across multiple days or submitted by another channel.

## Daily transfer‑out limit via mobile and online
- The maximum you can transfer out per day is $15,000.
- Both scheduled and immediate transfers count toward $15,000.

## What counts toward your limits
- All mobile check deposits made within the same calendar day apply to the $7,500 cap.
- Internal and external transfers initiated in digital banking apply to the $15,000 cap.

## Managing activity within limits
- If you are approaching $7,500, hold additional deposits for a subsequent day to avoid rejection.
- For larger payments, plan multiple transfers across days so each stays within $15,000.
- Check your remaining limit in digital banking before initiating additional activity.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_006.json; id: doc_business_savings_accounts_emerald_saver_006 -->
## Emerald Saver Account: Transferring funds to external banks

## Standard external transfer timing
- Transfers to external banks typically complete in 2 business days from the date you initiate the transfer.
- Processing can vary based on the receiving institution's posting practices, but 2 business days is the standard window.

## Outgoing domestic wires
- If you need expedited movement, you can send a domestic wire for a fee of 20.
- Wires are best for time‑sensitive disbursements when you prefer certainty over standard transfer timing.

## Best practices
- Initiate transfers early in the business day to provide the full 2 business day window.
- Verify recipient account details before submission to avoid delays that could extend beyond 2.
- Use wires when payment timing is critical and the 20 is acceptable for your use case.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_007.json; id: doc_business_savings_accounts_emerald_saver_007 -->
## Emerald Saver Account: Adding authorized users

## Access limits
- You can add up to 3 authorized users to your Emerald Saver account.
- Configure roles and permissions for each user so they have appropriate access without exceeding 3.

## Same‑day ACH availability
- Same‑day ACH transfers for this account tier are enabled: No.
- Plan approvals and scheduling with this capability in mind, especially for time‑sensitive payouts.

## How to add a user
- From your business profile, choose the option to add an authorized user.
- Enter the user's details and select their permissions for viewing, transferring, and approvals.
- Confirm and save. The user receives an invitation to set up secure access.

## Tips for secure administration
- Review user access regularly and remove users who no longer need it to remain within 3.
- Use granular permissions to restrict high‑risk actions if No is not available for your workflow.

---

<!-- source: documents/doc_business_savings_accounts_emerald_saver_008.json; id: doc_business_savings_accounts_emerald_saver_008 -->
## Emerald Saver Account: Business Credit Card APY Bonuses

## Available APY Bonuses by Eligible Business Credit Card

The following APY bonuses apply to your Emerald Saver when you hold and link an eligible Business Rewards Card:

| Card Tier | APY Bonus (percentage points added to Emerald Saver APY) |
|---|---|
| Business Silver Rewards Card | 0.12% |
| Business Gold Rewards Card | 0.28% |
| Business Platinum Rewards Card | 0.52% |

Note: The bonus is additive to your Emerald Saver APY (i.e., it increases your APY by the stated number of percentage points).

## Eligibility and Application Rules

- You must hold an eligible Business Rewards Card and the Emerald Saver under the same legal business entity.
- Your card must be open and in good standing for the bonus to apply.
- Only one card-based APY bonus applies per Emerald Saver account. If you hold multiple eligible cards, the single highest tier bonus is applied.
- The bonus begins after Rho verifies your eligible card status and linkage to your Emerald Saver. It appears in your displayed APY and applies to interest accrued from the effective date forward.
- Interest accrued before the bonus effective date is not adjusted or retroactively increased.
- If you upgrade or downgrade your eligible card, your APY bonus changes to match the new tier once the change is verified.
- If the eligible card is closed, suspended, or becomes ineligible, the APY bonus is removed.

## How to Activate Your Bonus

1. Confirm your Emerald Saver and eligible Business Rewards Card are registered to the same business.
2. Link your eligible card to your Emerald Saver:
   - In online banking, open your Emerald Saver account and use the option to link an eligible Business Rewards Card; or
   - Contact Rho-Bank support to request linkage.
3. Await confirmation that the card is linked and eligible.
4. Verify your displayed Emerald Saver APY reflects the applicable bonus.

Tip: After linkage, check your APY display and your next interest accrual period to confirm the bonus is in effect.

## Changes in Card Tier: What You Can Expect

- Moving from Business Silver to Business Gold increases your APY bonus from 0.12% to 0.28%.
- Moving from Business Gold to Business Platinum increases your APY bonus from 0.28% to 0.52%.
- If you no longer hold an eligible card, you lose the applicable bonus (e.g., up to 0.52% if you previously held Business Platinum).

## Troubleshooting

- The bonus is not showing: Confirm the card is linked to the same business entity, is open and in good standing, and that linkage has been verified.
- Multiple eligible cards: Only the single highest tier bonus applies; bonuses do not stack.
- Timing questions: The bonus appears after verification and applies prospectively to interest accruals going forward.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_001.json; id: doc_business_savings_accounts_gold_plus_saver_001 -->
## Gold Plus Saver Account: Complete Guide

## What you earn on Gold Plus Saver

- Base APY on your balance: 5.0%
- Eligible Business Rewards Card holders receive an APY boost:
  - Business Silver Rewards Card: +0.22%
  - Business Gold Rewards Card: +0.45%
  - Business Platinum Rewards Card: +0.7%

### APY examples
- With no eligible card: 5.00% (base 5.0%)
- With Business Silver Rewards Card: 5.22% (5.0% + 0.22%)
- With Business Gold Rewards Card: 5.45% (5.0% + 0.45%)
- With Business Platinum Rewards Card: 5.70% (5.0% + 0.7%)

Tip: If you hold more than one eligible card, contact support to confirm how your APY bonus is applied.

---

## Balance requirement and monthly maintenance fee

- Minimum balance to maintain the account: $25,000
- Monthly maintenance fee if the minimum balance is not met: $15.00

Practical guidance:
- Keep your ledger balance at or above $25,000 to avoid the $15.00 fee in a given statement cycle.
- If you anticipate a temporary dip below $25,000, consider pausing investment sweeps (see below) or scheduling inbound transfers in advance to remain fee-exempt.

---

## Investment sweep integration

Automate excess cash deployment and replenishment without manual intervention.

### How sweeps work
- Outbound sweeps: When your Gold Plus Saver balance exceeds a threshold you set, excess funds are automatically swept to your linked investment destination.
- Inbound sweeps: If your balance falls below your floor, funds are automatically returned to your Gold Plus Saver to restore liquidity.

### Configuration options to set
- Thresholds: Choose a target balance (cash you want to keep in the account) and a floor (minimum level that triggers inbound sweeps).
- Directionality: Enable both outbound and inbound sweeps or inbound only, depending on your liquidity needs.
- Frequency: Select whether sweeps run automatically on a schedule or only when manually initiated.
- Minimum sweep size: Set a minimum dollar amount per sweep to avoid micro-movements.

Recommended practices:
- Set your floor at or above $25,000 to minimize the chance of incurring the $15.00 fee.
- Before large outgoing payments, temporarily disable outbound sweeps or increase your target balance to ensure cash availability.
- Review sweep activity regularly and adjust thresholds as your average daily balance changes.

Operational notes:
- Sweeps may be affected by banking holidays or processing windows. If you need funds available on a specific date, plan ahead and use priority support to coordinate timing.
- You can pause or resume sweeps at any time; paused periods do not affect your APY.

---

## Enhanced transfer limits

Gold Plus Saver offers elevated transfer capacity for established businesses.

What you can do:
- Initiate larger one-time transfers by coordinating in advance through priority support to ensure smooth processing.
- Request temporary limit increases for time-sensitive payments; provide transaction details and timing to expedite review.
- For recurring large transfers, set up a predictable schedule so limits can be tailored to your expected flow.

Best practices:
- Submit large transfer requests earlier in the business day to reduce the risk of cutoff delays.
- If a large outgoing transfer could reduce your balance below $25,000, adjust sweep settings or stage inbound funds in advance to avoid the $15.00 fee.

---

## Priority support for Gold Plus Saver

Your account includes expedited assistance.

Use priority support to:
- Confirm your current APY and any applicable Business Rewards Card bonus.
- Configure, pause, or adjust investment sweep thresholds before major cash movements.
- Coordinate large transfers, including temporary limit increases and timing considerations.
- Investigate any assessment of the $15.00 if you believe the $25,000 requirement was met.

What to include in your request:
- Account name and last four digits of the account number
- Desired action (e.g., adjust sweep thresholds, schedule a large transfer)
- Amount, date, and any timing constraints
- Contact details for real-time follow-up

---

## Quick scenarios

- Maximize yield with a Business Rewards Card:
  - Holding a Business Platinum Rewards Card increases your APY from 5.0% to 5.70% (+0.7%).
- Avoiding the monthly maintenance fee:
  - Keep your balance at or above $25,000. If a planned payment may drop you below this level, pause outbound sweeps and schedule an inbound transfer to replenish before the cycle ends.
- Preparing for a large vendor payment:
  - One week prior, raise your sweep target balance and contact priority support to confirm transfer capacity and timing. After payment clears, restore your previous sweep settings.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_002.json; id: doc_business_savings_accounts_gold_plus_saver_002 -->
## Gold Plus Saver Account: Investment sweep integration

## Availability and status
- Automatic investment sweeps are Yes for this account tier.
- When enabled in your account settings, excess balances above the configured threshold are directed to your linked investment account.

### Threshold and sweep logic
- Sweeps are evaluated against a balance threshold of $50,000.
- When your end-of-day available balance exceeds $50,000, the amount above this threshold becomes eligible for a sweep.
- If your balance subsequently moves near the threshold, sweep activity may pause to maintain at least $50,000 in the account.

### Managing your sweep
- You can toggle the sweep feature on or off in your account controls when Yes is supported.
- The threshold is set at $50,000 for this account.

### Tracking and reconciliation
- Sweep activity appears in your transaction history as transfers between your savings account and the linked investment account.
- For audit clarity, label reconciliation entries to identify the portion of funds maintained at or above $50,000.

### Best practices
- Maintain operating cash at or above $50,000 to reduce unnecessary reversals.
- Review sweep entries during monthly close to confirm transfers align with your cash policy.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_003.json; id: doc_business_savings_accounts_gold_plus_saver_003 -->
## Gold Plus Saver Account: Priority support and quarterly reviews

## Priority support access
- Your account is enrolled in the enhanced support tier.
- You receive expedited routing when you contact Rho-Bank through in-app chat or by phone.
- Identify yourself as a Gold Plus Saver client to ensure your case is handled under the enhanced pathway.

### How to engage support effectively
- Provide your account name, recent transaction details, and any relevant screenshots when opening a ticket.
- For transfer-related questions, include the destination, reference, and timing details so the team can act without delay.

## Quarterly financial reviews
- Quarterly financial review sessions are included: Yes.
- Use these sessions to align your cash strategy, reserve targets, and savings utilization with your operating needs.

### Scheduling and preparation
- Request a session through your relationship channel and indicate preferred time windows.
- Prepare recent statements, treasury policy notes, and cash flow projections so your advisor can tailor recommendations.
- After the session, document any agreed actions and assign owners to follow through.

### Topics commonly addressed
- Liquidity coverage targets and how they relate to your savings balance.
- Seasonal cash cycles and how to plan deposits or withdrawals accordingly.
- Controls and approvals you want in place for higher-velocity periods.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_004.json; id: doc_business_savings_accounts_gold_plus_saver_004 -->
## Gold Plus Saver Account: Withdrawal limits

## Monthly withdrawal allowance
- You may make up to 30 withdrawals during each monthly cycle.
- The limit applies to outbound movements such as electronic transfers, outgoing wires, and internal transfers from this savings account.

### What counts toward the limit
- Transfers from this account to external banks.
- Internal transfers to other Rho-Bank accounts owned by your business.
- Outgoing wire transfers from this savings account.

### Managing your usage
- Consolidate multiple smaller transfers into a single planned withdrawal when appropriate.
- Schedule payments to group activity on fewer days to preserve remaining withdrawals.
- Monitor your remaining count in your account dashboard so you do not exceed 30.

### If you reach the limit
- Additional withdrawal requests may be delayed, declined, or require assistance.
- If you consistently need more than 30 withdrawals, consider adjusting your payment cadence or using a separate operating account for higher-frequency activity.

### Tips
- Align routine payouts and vendor runs to minimize count usage.
- Reserve withdrawals for planned disbursements rather than ad-hoc moves.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_005.json; id: doc_business_savings_accounts_gold_plus_saver_005 -->
## Gold Plus Saver Account: Mobile banking and deposit limits

## Mobile check deposit
- Your daily mobile deposit limit is $15,000. Deposits above this amount are not accepted via mobile on the same day.
- Endorse checks clearly and use well-lit images to reduce rejections.
- If you approach $15,000, consider depositing remaining items on a later day or using an alternative deposit method.

### Best practices for mobile deposits
- Verify payee, amount, and endorsement before submission.
- Retain the physical check until it clears in your account.

## Outbound transfer limits
- The maximum daily transfer amount from this account is $50,000.
- This cap applies across supported transfer methods initiated from this savings account.

### Managing daily caps
- Batch payments to stay within $50,000.
- For transactions exceeding $50,000, split transfers over multiple days or choose another permitted method consistent with policy.

### Visibility and controls
- Review your daily totals before initiating new payments to avoid surpassing $50,000.
- Use approval workflows to ensure large movements are planned within available headroom.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_006.json; id: doc_business_savings_accounts_gold_plus_saver_006 -->
## Gold Plus Saver Account: Transferring funds to external banks

## Processing timelines
- Standard external bank transfers typically complete within 1 business days after initiation, subject to cutoffs and verification.
- Transfers may post sooner or later depending on receiving-bank schedules and reviews.

## Wire transfers and fees
- Outgoing domestic wires from this savings account incur a fee of $10 per transfer.
- Use wires when speed and finality are required and you accept the $10 cost.

## Choosing a method
- For routine payments where timing flexibility exists, standard external transfers are appropriate and usually settle within 1 business days.
- For time-sensitive obligations, choose an outgoing wire and account for the $10 fee.

## Tracking and support
- Monitor transfer status in your activity view and retain confirmation details for reconciliation.
- If a transfer remains pending beyond expected timing, contact support with the transfer reference for assistance.

---

<!-- source: documents/doc_business_savings_accounts_gold_plus_saver_007.json; id: doc_business_savings_accounts_gold_plus_saver_007 -->
## Gold Plus Saver Account: Same-day ACH transfers

## Availability
- Same-day ACH transfers are enabled for this account tier: Yes.
- When available, eligible payments submitted within processing windows are targeted for same-day settlement.

## User access and approvals
- You can designate up to 6 authorized users to initiate or approve same-day ACH transfers on this account.
- Assign roles to ensure initiators and approvers are clear, and maintain separation of duties where appropriate.

## Initiation guidelines
- Confirm recipient details and bank routing information before submitting to reduce exceptions.
- Submit early in the banking day to provide sufficient time for review and processing within same-day windows.
- Maintain sufficient collected funds before initiation to avoid delays.

## Exceptions and holds
- Transactions may be held for review based on risk checks, recipient data, or unusual patterns.
- If a same-day request does not qualify, it may be routed to the next available processing window.

## Reconciliation
- Label same-day ACH payments distinctly in your ledger to separate them from standard ACH activity.
- Retain confirmations for audit trails, including initiator and approver details.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_001.json; id: doc_business_savings_accounts_gold_saver_account_001 -->
## Gold Saver Account: Understanding Tiered Interest Rates up to 3.25%

## How tiered APY applies to your balance
Each portion of your balance earns according to the tier it falls into. Funds do not all earn the same rate if your balance spans multiple tiers.

### Tier APYs
| Tier | Annual Percentage Yield |
|------|--------------------------|
| First tier | 2.5% |
| Second tier | 3.0% |
| Third tier | 3.25% |

### How earnings are allocated
- The portion of your balance in the first tier earns 2.5%.
- The portion that reaches the second tier earns 3.0%.
- Any portion that moves into the third tier earns 3.25%.

### Helpful notes
- Tiered APY applies progressively. Amounts in lower tiers continue to earn their respective APYs even if your balance qualifies for a higher tier.
- If your balance fluctuates, only the portion residing in a given tier earns that tier’s APY.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_002.json; id: doc_business_savings_accounts_gold_saver_account_002 -->
## Gold Saver Account: How Automated Sweeps Work with Business Checking

## Overview of automated sweeps
Automated sweeps move available funds between your business checking and savings to help you maintain working capital while capturing interest on excess balances.

### When sweeps run
- Sweeps are evaluated on a daily cadence.

### Checking balance threshold
- Your checking account aims to maintain at least $1,000.
- When available funds exceed this threshold, the excess becomes eligible to move into savings.

### What happens during a sweep
- The system checks your checking balance against the threshold.
- Eligible excess is transferred into savings to optimize idle funds.
- If your checking balance is at or below $1,000, no sweep to savings occurs.

### Managing sweeps
- You can monitor sweep activity in your account activity view.
- If you anticipate large outgoing payments, ensure your checking balance remains at or above $1,000 so that a sweep does not reduce funds needed for those payments.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_003.json; id: doc_business_savings_accounts_gold_saver_account_003 -->
## Gold Saver Account: Optimizing Your Balance for Maximum Interest

## Know your tier boundaries
Understanding where your balance sits within tiers helps you align cash levels with your yield goals.

### Balance ranges
| Tier segment | Balance range |
|--------------|---------------|
| First | Up to $37,500 |
| Second | Above $37,500 and up to $112,500 |
| Third | Above $112,500 |

### Strategies to consider
- Plan cash levels so that idle funds reside in the highest applicable tier without disrupting operational needs.
- Time discretionary deposits so they land when your balance would otherwise fall below a tier boundary you intend to maintain.
- If you anticipate withdrawals, consider maintaining a buffer above a boundary to avoid unintended movement into a lower tier.

### Ongoing reviews
- Periodically review upcoming cash inflows and outflows to keep your month-end and mid-cycle balances aligned with your target tier positioning.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_004.json; id: doc_business_savings_accounts_gold_saver_account_004 -->
## Gold Saver Account: Integration with Business Checking

## How integration supports automated movement
Linking your business checking enables automatic movement of eligible funds into savings when criteria are met, helping you keep operating funds available while capturing interest on surplus balances.

### Fees and thresholds specific to integration
- Monthly maintenance fee: $10.00.
- Minimum amount required to trigger a sweep transfer: $100.
- Automatic sweep transfer fee: $0.00.

### How sweep initiation works
- A sweep is considered only when the amount available to move meets or exceeds $100.
- If activity in checking reduces available funds below the amount needed, no sweep occurs.

### Practical tips
- Leave headroom in checking for pending transactions so that only true excess is moved.
- Review sweep activity and the monthly maintenance fee line item to reconcile your cash management strategy with actual results.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_005.json; id: doc_business_savings_accounts_gold_saver_account_005 -->
## Gold Saver Account: Mobile banking and deposit limits

## Daily limits
- Mobile check deposit daily limit: $10,000.
- Daily outbound transfer cap from savings: $25,000.

### Best practices
- If a mobile deposit would exceed your daily limit, consider depositing on a subsequent business day.
- For large outbound transfers that would exceed the daily cap, plan multiple transfer days or use an alternative transfer type that fits your needs.

### Managing submissions
- Submit deposits and transfers earlier in the day to allow time to address any validation requests.
- Retain deposit confirmations for reconciliation in your accounting platform.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_006.json; id: doc_business_savings_accounts_gold_saver_account_006 -->
## Gold Saver Account: Same-day ACH and wire transfers

## Same-day ACH availability
- Same-day ACH transfers for this account tier: Yes.

### Using same-day ACH
- Initiate transfers as early as possible to maximize the likelihood of same-day processing.
- Ensure recipient details are accurate to avoid delays.

## Wire transfers
- Outgoing domestic wire fee: 15.

### Recommendations
- Use same-day ACH when speed and cost are primary considerations and eligibility is met.
- Use wires when you need guaranteed bank-to-bank delivery with detailed beneficiary instructions.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_007.json; id: doc_business_savings_accounts_gold_saver_account_007 -->
## Gold Saver Account: Transferring funds to external banks

## Processing timeline
- Standard external transfers typically complete in 1 business days, depending on receiving bank processing.

## Daily transfer maximum
- You can transfer up to $25,000 per day from savings to external banks.

### How to initiate an external transfer
- Add and verify the external account in your transfers hub.
- Select the external destination and choose the transfer amount within your available daily limit.
- Review details carefully before confirming the transfer.

### Troubleshooting
- If a transfer has not arrived after the typical processing window, verify recipient account details and check for status updates in your activity view.
- If you reach the daily limit, schedule the remaining amount for a subsequent business day.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_008.json; id: doc_business_savings_accounts_gold_saver_account_008 -->
## Gold Saver Account: Adding authorized users to your account

## Access limits
- You can add up to 5 authorized users to your Gold Saver Account.

## How to add authorized users
- Navigate to account settings and choose user management.
- Enter the individual’s name and email address.
- Assign permissions appropriate to their responsibilities.
- Send the invitation and confirm when access is accepted.

## Managing permissions
- Adjust permissions at any time to align with role changes or segregation of duties.
- Require dual review for sensitive actions by assigning distinct roles to different users.

## Removing or suspending access
- Temporarily suspend a user to pause access during staffing changes.
- Remove a user when access is no longer required, and audit recent activity as part of your offboarding checklist.

---

<!-- source: documents/doc_business_savings_accounts_gold_saver_account_009.json; id: doc_business_savings_accounts_gold_saver_account_009 -->
## Gold Saver Account: Business Credit Card APY Bonuses

## APY bonus amounts by eligible business card
The following APY bonuses are available on your Gold Saver Account when you hold an eligible Rho Business Rewards Card. Each bonus is added as percentage points to your existing Gold Saver Account APY.

- Business Silver Rewards Card: 0.2% percentage points
- Business Gold Rewards Card: 0.4% percentage points
- Business Platinum Rewards Card: 0.6% percentage points

### Summary table
| Eligible card | APY bonus (percentage points) |
| --- | --- |
| Business Silver Rewards Card | 0.2% |
| Business Gold Rewards Card | 0.4% |
| Business Platinum Rewards Card | 0.6% |

## How the APY bonus is applied
- The applicable APY bonus is added to the APY associated with your current Gold Saver Account balance tier.
- The adjusted APY (base APY plus any applicable bonus) is used to calculate interest accrued on your Gold Saver Account.
- If your card eligibility changes, your Gold Saver Account APY will be updated after the change is processed and reflected in your account details.

## Example calculations
- If your base Gold Saver APY is X%, and you hold a Business Silver Rewards Card, your effective APY becomes X% + 0.2%.
- If your base Gold Saver APY is X%, and you hold a Business Gold Rewards Card, your effective APY becomes X% + 0.4%.
- If your base Gold Saver APY is X%, and you hold a Business Platinum Rewards Card, your effective APY becomes X% + 0.6%.

## How to confirm your APY bonus
1. Sign in to your Rho account.
2. Open your Gold Saver Account details.
3. Check the APY displayed; if you are eligible, it will include the applicable APY bonus shown above.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_001.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_001 -->
## Joint Business Holders: Adding Multiple Account Owners

## Eligibility and limits
You can add joint business account owners up to a maximum of 4.

## How to add a new owner
- Gather required details for the prospective owner, including legal name, contact information, tax identification, and role within the business.
- From your account dashboard, open the ownership or account access section and choose Add owner.
- Enter the owner’s details exactly as they appear on official records, then submit for review.
- Complete identity verification and any business authorization steps requested during submission.
- Review the ownership agreement and any updates to account responsibilities, then confirm the addition.

## Assigning roles during the addition process
- If you plan to assign Admin, Finance, or Auditor access to a new owner at the time of addition, you can apply those permissions as part of the same request.
- The one-time fee for setting up advanced user roles and permissions is $0.00.

## After submission
- Each added owner will receive an invitation to accept ownership and complete any remaining verification tasks.
- You can monitor the status of each invite and resend or cancel invitations if needed.
- Once accepted and verified, the new owner will appear in your ownership list and, if assigned, their user role will be active.

## Tips for smooth processing
- Ensure the business name and registration details match exactly across all documents.
- Use a consistent business email domain for ownership invitations to help with recognition and delivery.
- Confirm that every owner understands their responsibilities and any dual-approval rules that may apply to high-impact actions.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_002.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_002 -->
## User Roles: Understanding Admin, Finance, and Auditor Access Levels

## Admin access
- Can approve transactions without additional authorization up to $100,000.
- Has full control over user provisioning, role assignments, and permissions configuration.
- Can view comprehensive account activity, including payment workflows and access changes.

## Finance access
- Can approve transactions without additional authorization up to $50,000.
- Can initiate and manage payments, view balances, and reconcile cash activity.
- Can access statements and reports necessary for accounting and treasury functions.

## Auditor access
- Read-only visibility into transactions, statements, and activity logs.
- Cannot initiate or approve transactions, edit users, or alter account settings.
- Intended for independent review and compliance oversight without operational control.

## Choosing the right role
- Use Admin for policy control and oversight where approval authority and configuration rights are required.
- Use Finance for day-to-day operational processing and reconciliation where limited approval authority is appropriate.
- Use Auditor for independent review where no operational changes are permitted.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_003.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_003 -->
## User Roles: Setting Up and Managing User Permissions

## Before you begin
Confirm that your organization plans to use Admin, Finance, and Auditor roles and that you have the authority to assign and manage permissions.

## Create and assign roles
- Open the user management section and select Add user or Edit user.
- Choose the desired role: Admin, Finance, or Auditor.
- Apply granular permissions consistent with your internal policies and segregation-of-duties standards.
- Save changes and send the user an invitation to activate access.

## Limits and fees
- You can assign roles to a maximum of 15 users.
- The one-time fee for setting up advanced user roles and permissions is $0.00.

## Ongoing management
- Modify a user’s role at any time by editing their profile and updating permissions.
- Suspend or restore access as needed to reflect personnel changes.
- Periodically review role assignments to ensure least-privilege access remains in place.

## Recommended maintenance practices
- Conduct regular access certifications to confirm each user’s role is still appropriate.
- Document approval flows and maintain evidence of changes for audit readiness.
- Align permissions with internal policies governing payments, reconciliations, and reviews.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_004.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_004 -->
## User Roles: What Can Each Role Access and Modify?

## Admin capabilities
- Approve transactions without additional authorization up to $100,000.
- Create, edit, and remove users; assign roles; and configure permissions.
- Modify account-level settings that affect payment workflows and access policies.
- View and export complete account activity and audit records.

## Finance capabilities
- Initiate payments, manage payables and receivables, and reconcile activity.
- Approve transactions within their assigned authority and participate in approval workflows.
- Access statements, reports, and operational dashboards needed for accounting and treasury tasks.
- Cannot modify global access policies or remove Admin privileges.

## Auditor capabilities
- Read-only access to historical account activity and related documents for 48 months.
- View audit logs, statements, and exported reports without the ability to initiate or approve changes.
- Cannot alter user permissions, approval policies, or account configurations.

## Practical guidance
- Assign Admins sparingly and reserve configuration authority for designated owners or controllers.
- Place operational staff in Finance to align approval and processing duties with internal controls.
- Provide Auditors with scoped, read-only visibility sufficient for independent review.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_005.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_005 -->
## Joint Business Holders: Legal Requirements and Documentation

## Ownership structure and limits
- You may designate up to 4 joint business account holders.
- Ensure your corporate governance documents authorize multiple holders and reflect current officers or managers.

## Required documentation
- Formation and registration documents that establish legal existence and authority to bank.
- A resolution or comparable authorization naming the individuals who may act on behalf of the business.
- Identity verification materials for each holder, along with any required beneficial ownership information.
- Tax identification and business contact details that match state or country records.

## Dual authorization considerations
- The dual-authorization control Yes applies to certain transactions and high-impact account actions.
- When this control is in effect, specified actions must be approved by separate authorized users before completion.
- Document your internal approval policy and ensure all holders acknowledge the required review and approval flow.

## Submission guidance
- Provide consistent legal names across all documents and avoid abbreviations that do not appear in official records.
- Maintain current governance documents to prevent delays when adding or updating holders.
- Retain copies of resolutions and authorization evidence for audits and compliance reviews.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_006.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_006 -->
## User Roles: Removing or Changing User Access

## Initiating a role change
- Open the user management section and select the user you want to update.
- Choose Change role or Remove access, then select the new role or disable access entirely.
- Provide a brief reason for the change to preserve a clear audit trail.

## Security delay and notifications
- For security, changes are implemented after 48 hours.
- During this period, notifications are sent to relevant Admins so that any unintended change can be reviewed.
- You can cancel a pending change within the notification window if it was submitted in error.

## Capacity and planning
- Keep track of your role assignments to stay within the limit of 15.
- When removing users, consider reassigning operational responsibilities to maintain business continuity.
- Confirm that payment approval policies still function as expected after role changes.

## Post-change verification
- After the change takes effect, verify the user’s new access by reviewing their permissions and test-viewing impacted workflows.
- Update internal access inventories and notify stakeholders of the completed change.
- Retain records of approvals and rationale for compliance and audit readiness.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_007.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_007 -->
## Joint Business Holders: Rights and Responsibilities of Each Holder

## Rights of each holder
- Access to account information, including balances, transactions, and statements, consistent with assigned permissions.
- Ability to initiate account actions as permitted and participate in approval workflows.
- Receipt of account notifications related to ownership and significant activity.

## Responsibilities of each holder
- Maintain accurate business and personal information as required for compliance.
- Safeguard credentials and adhere to internal security policies.
- Follow approval workflows and ensure appropriate segregation of duties.

## Dual authorization obligations
- If the control Yes is in place, certain transactions and sensitive actions require approvals from more than one authorized user.
- The requirement applies when a transaction meets or exceeds the trigger amount of $25,000.
- Each holder is responsible for timely review and approval in accordance with the business’s policy.

## Dispute and governance considerations
- Use written procedures to define who can initiate, review, and finalize account actions.
- Ensure that every holder understands how approvals are routed and documented.
- Retain evidence of approvals and policy acknowledgments for future audits and regulatory requests.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_008.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_008 -->
## User Roles: Best Practices for Access Management

## Role assignment and least privilege
- Grant Admin rights only to users who need to configure policies and manage others.
- Place operational staff in Finance when they must initiate or approve payments within defined limits.
- Provide Auditor access for independent review without the ability to alter data or settings.

## Approval controls
- Align Finance approval authority with internal policies, ensuring that transactions are only approved without additional authorization up to $50,000.
- Enforce dual approvals for sensitive payments and high-impact changes by setting policies that trigger dual authorization at $25,000.
- Review approval routing to prevent overlap between requestors and approvers.

## Periodic reviews
- Perform recurring access certifications to validate that each user’s role remains appropriate.
- Compare role assignments against job functions and adjust when responsibilities change.
- Document exceptions and obtain management sign-off for any elevated access.

## Monitoring and documentation
- Monitor for changes in payment patterns and investigate anomalies.
- Maintain clear records of role assignments, approvals, and policy changes for audit readiness.
- Provide targeted training so users understand responsibilities associated with their role.

---

<!-- source: documents/doc_business_savings_accounts_joint_business_holders_+_user_roles_009.json; id: doc_business_savings_accounts_joint_business_holders_+_user_roles_009 -->
## User Roles: Audit Trail and Activity Monitoring by Role

## Activity log retention
- User activity logs are retained for 5 years, covering sign-ins, permission changes, approvals, and key configuration updates.
- Retention ensures traceability for internal reviews, external audits, and regulatory inquiries.

## Auditor visibility
- Auditors have read-only access to historical data for 48 months.
- This includes statements, transaction details, and activity logs needed for independent testing and verification.

## Role change monitoring
- When a role change is requested, notifications are issued and the change takes effect after 48 hours.
- The notification window provides a safeguard to detect and reverse unintended or unauthorized requests before implementation.

## Reviewing activity by role
- Filter activity logs by role to evaluate Admin configuration changes, Finance payment actions, and Auditor access reviews.
- Export filtered logs for inclusion in control testing and audit workpapers.
- Maintain evidence of review, including the reviewer, date, and scope, in your compliance repository.

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_001.json; id: doc_business_savings_accounts_platinum_reserve_account_001 -->
## Platinum Reserve Account: Enterprise Business Savings Overview

## What you earn
- Annual Percentage Yield: 5.0% with daily compounding

## Balance requirements
- Minimum to open and maintain the account: $100,000

## Who this account serves
Designed for enterprises that prioritize capital preservation, liquidity visibility, and operational efficiency while keeping surplus cash productive.

## What you can expect
- Daily interest compounding aligned to your actual ledger balance
- A comprehensive liquidity dashboard for real-time visibility across funds
- Same-day transfer capabilities for rapid movement of funds
- Dedicated account management for onboarding, optimization, and ongoing support

## How to get started
- Confirm you can meet the ongoing balance threshold of $100,000
- Prepare your treasury team’s access needs and governance model ahead of onboarding
- Align internal cash management policies with a daily-compounding savings framework

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_002.json; id: doc_business_savings_accounts_platinum_reserve_account_002 -->
## Platinum Reserve Account: Daily Interest Compounding Explained

## How daily compounding works
- Interest is calculated using a daily periodic rate derived from 5.0%
- The daily periodic rate is applied to your end-of-day ledger balance
- Earned interest is added to principal each day, so subsequent days earn interest on a growing balance

## Practical implications for treasury
- Earlier deposits and fewer idle intervals can increase effective earnings under daily compounding
- Large intra-day withdrawals reduce the principal used for that day’s accrual

## Interaction with fees
- The monthly maintenance fee of $50.00 reduces the available balance when assessed, which can modestly lower subsequent daily accruals until offset by additional interest or deposits

## Verification and reporting
- You can validate accruals by comparing the daily rate derived from 5.0% to your posted end-of-day balances
- Use period-end statements to reconcile total interest credited against daily changes in principal

## Optimization tips
- Maintain stable balances to maximize the effect of compounding
- Schedule predictable disbursements to minimize reductions in end-of-day balances
- Review the impact of $50.00 in your monthly yield analysis

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_003.json; id: doc_business_savings_accounts_platinum_reserve_account_003 -->
## Platinum Reserve Account: Using the Liquidity Reporting Dashboard

## Access and navigation
- Sign in and open the liquidity dashboard from your main navigation
- Use the global filters to refine by account, entity, or classification

## Data freshness
- The dashboard refreshes approximately every 32 minutes
- A status indicator shows when the latest refresh completed

## Historical coverage
- You can review historical liquidity trends for up to 24 months
- Apply consistent filters when comparing different periods to ensure apples-to-apples insights

## Working with views
- Create and save custom filter sets for recurring reviews
- Pin key metrics to the top of your view for faster oversight

## Reconciliation workflow
- Compare dashboard balances to statement snapshots for the same date range
- Investigate variances by drilling into transaction-level detail within the filtered view

## Troubleshooting
- If data appears stale, confirm the last refresh time and reapply filters
- For missing history within the 24-month window, verify entity or account scoping in your saved view

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_004.json; id: doc_business_savings_accounts_platinum_reserve_account_004 -->
## Platinum Reserve Account: Eligibility Requirements for Enterprises

## Balance thresholds
- Minimum balance to open and maintain the account: $100,000
- Minimum daily balance to waive the monthly maintenance fee: $250,000

## Organizational readiness
- Ensure treasury policies support ongoing maintenance of balances at or above $100,000
- Establish governance for who can initiate, approve, and audit activity

## Documentation and review
- Prepare standard corporate documentation and authorized signer details
- Ensure internal controls for liquidity oversight are documented before onboarding

## Maintaining eligibility
- Monitor daily balances and set alerts to avoid dipping below $100,000
- If pursuing a fee waiver strategy, maintain an operating buffer above $250,000
- Periodically review cash forecasts to align inflows and outflows with required thresholds

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_005.json; id: doc_business_savings_accounts_platinum_reserve_account_005 -->
## Platinum Reserve Account: Advanced Cash Flow Analytics and Reporting

## Analytics workspace
- Build consolidated views of inflows and outflows using configurable categories and tags
- Use attribution filters to isolate drivers of variance across periods

## Custom report exports
- Export up to 30 custom liquidity reports per month
- Save report templates with predefined filters to streamline recurring analysis
- Include metadata and category mappings in each export for easier downstream reconciliation

## API access to dashboard data
- Availability: Yes
- Request access by submitting an API access request from your administrative settings
- Generate credentials, store them securely, and limit scope to the minimum required datasets
- Use separate credentials for non-production and production to support safe change management
- Rotate credentials on a regular schedule and revoke unused tokens promptly

## Data governance guidance
- Align exported data and API usage with your internal retention and privacy policies
- Validate report totals against the dashboard before distribution to stakeholders

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_006.json; id: doc_business_savings_accounts_platinum_reserve_account_006 -->
## Platinum Reserve Account: Integration with Enterprise Treasury Tools

## Integration patterns supported
- Direct file exchange with structured layouts for balances and transactions
- API-based connections for near-real-time synchronization with treasury workstations and ERPs
- Secure upload workflows for manual updates when automation is not yet in place

## Implementation support
- You are assigned 2 dedicated relationship managers who coordinate technical scoping, timelines, and stakeholder alignment
- Expect guided mapping of data fields to your internal chart of accounts and liquidity taxonomy

## Testing and validation
- Establish a controlled test cycle that mirrors production workflows
- Validate record counts, amounts, and categorizations against source data before promoting changes

## Ongoing change management
- Maintain a documented runbook for integration dependencies and escalation paths
- Schedule periodic reviews with your assigned managers to assess performance and adjust mappings as your treasury model evolves

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_007.json; id: doc_business_savings_accounts_platinum_reserve_account_007 -->
## Platinum Reserve Account: Same-day transfers and wire capabilities

## Same-day ACH
- Availability: Yes
- Use for time-sensitive disbursements that require rapid settlement within the banking day
- Confirm recipient details and approval routing before submission to avoid returns

## Wire transfers
- Outgoing domestic wire transfer fee: $0
- Suitable for high-value, time-critical payments where finality is essential
- Verify beneficiary instructions carefully and maintain dual approval for risk control

## External bank transfers
- Processing time for external bank transfers: 0 business days
- Schedule transfers earlier in the day to align with cutoff windows and improve posting certainty

## Operational recommendations
- Maintain updated recipient libraries to reduce entry errors
- Use payment notes to facilitate downstream reconciliation

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_008.json; id: doc_business_savings_accounts_platinum_reserve_account_008 -->
## Platinum Reserve Account: Mobile banking and deposit limits

## Mobile check deposit limits
- Daily mobile deposit limit: $25,000
- Review remaining daily capacity before submitting additional deposits to avoid holds or rejections

## Outgoing transfer limits
- Maximum daily transfer amount: $100,000
- For larger disbursements, plan multiple approvals and schedule transfers to remain within this threshold

## Best practices to stay within limits
- Monitor limit usage throughout the day and consolidate smaller items where appropriate
- Use descriptive memos to simplify reconciliation when splitting payments across days
- Establish internal approval gates that align with your daily thresholds

## Troubleshooting
- If a deposit or transfer is rejected, check current limit usage and resubmit after adjusting amounts or timing
- Maintain clear documentation for any split transactions to support audit trails

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_009.json; id: doc_business_savings_accounts_platinum_reserve_account_009 -->
## Platinum Reserve Account: Managing authorized users

## Access model
- Define roles for initiators, approvers, and viewers based on segregation-of-duties principles
- Scope permissions to the minimum necessary accounts and actions for each user

## Adding and removing users
- Add users from your administrative settings and assign roles during onboarding
- Remove access promptly when responsibilities change or a user departs
- Review permissions alongside role changes to prevent privilege creep

## User limits
- Maximum number of authorized users: 10
- Plan role assignments with this ceiling in mind, prioritizing shared operational mailboxes where appropriate

## Oversight and audit
- Conduct periodic access reviews and require attestations for high-privilege roles
- Use activity logs to verify that approvals and sensitive actions match your policy

---

<!-- source: documents/doc_business_savings_accounts_platinum_reserve_account_010.json; id: doc_business_savings_accounts_platinum_reserve_account_010 -->
## Platinum Reserve Account: Business Credit Card APY Bonuses

## Eligible Business Credit Cards and APY Bonuses

Holding an eligible Rho-Bank Business Rewards Card can increase the APY on your Platinum Reserve Account. The increase is additive to your current APY and is reflected in your displayed rate and daily interest accruals.

- Business Silver Rewards Card: adds 0.25% to your APY
- Business Gold Rewards Card: adds 0.5% to your APY
- Business Platinum Rewards Card: adds 0.8% to your APY

## How the APY Bonus Is Applied

- The bonus is added as a fixed number of percentage points to your Platinum Reserve Account’s APY based on your eligible card tier.
- The bonus is included in your total APY and affects interest that accrues daily and credits on your normal interest crediting schedule.
- The bonus applies only for the period during which you are eligible; if eligibility begins or ends mid-cycle, the APY used for daily accruals adjusts as of the effective date of that change.

## Verifying Your Bonus

- Check the APY shown in your Platinum Reserve Account details; the increase from your eligible card will be included in the displayed APY.
- Your interest activity will reflect the higher daily accrual associated with the bonus.
- If you hold more than one eligible card or have recently changed cards, contact your Rho-Bank representative to confirm which bonus is currently applied.

## Maintaining Eligibility

To keep the APY bonus active:
- Ensure the eligible Business Rewards Card remains active and in good standing.
- Keep the card associated with the same business entity that owns the Platinum Reserve Account.
- Notify Rho-Bank promptly if your business ownership structure or card status changes, so your APY can be updated accordingly.

## Starting, Changing, or Removing a Bonus

- New or upgraded card: Once eligibility is confirmed, your APY will reflect the applicable bonus going forward.
- Card downgrade, closure, or ineligibility: The APY bonus will no longer apply from the effective date of the change.
- Multiple cards: If your organization holds multiple eligible cards, your account will reflect the applicable bonus for your configuration; contact your Rho-Bank representative if you need confirmation.

## Example (for illustration only)

- If your Platinum Reserve Account APY is 3.00% and you hold a Business Platinum Rewards Card, your APY would increase by 0.8% to 3.80%.
- If your APY is 2.75% and you hold a Business Gold Rewards Card, your APY would increase by 0.5% to 3.25%.
- If your APY is 2.25% and you hold a Business Silver Rewards Card, your APY would increase by 0.25% to 2.50%.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_001.json; id: doc_business_savings_accounts_silver_plus_saver_001 -->
## Silver Plus Saver Account: Complete Guide

## Eligibility and Minimum Balance
- You must maintain a minimum balance of $5,000 to keep the Silver Plus Saver account in good standing.
- If your balance is anticipated to dip below $5,000, consider timing deposits and withdrawals to avoid falling under the requirement.

## Interest and APY Structure
- Balances below the tier 2 threshold earn 2.5% APY.
- Balances above the tier 2 threshold earn 4.0% APY.

### Relationship APY Bonuses
If you hold an eligible Business Rewards Card, an APY bonus is added to your base APY:
- Business Silver Rewards Card: +0.18% APY
- Business Gold Rewards Card: +0.38% APY
- Business Platinum Rewards Card: +0.62% APY

The bonus applies to the base APY for the balance tier you qualify for.

### Example APYs With Relationship Bonuses
Below are example total APYs when a relationship bonus applies:

- Balance below tier 2 threshold (base 2.5%):
  - With Business Silver Rewards Card: 2.68% (2.5% + 0.18%)
  - With Business Gold Rewards Card: 2.88% (2.5% + 0.38%)
  - With Business Platinum Rewards Card: 3.12% (2.5% + 0.62%)

- Balance above tier 2 threshold (base 4.0%):
  - With Business Silver Rewards Card: 4.18% (4.0% + 0.18%)
  - With Business Gold Rewards Card: 4.38% (4.0% + 0.38%)
  - With Business Platinum Rewards Card: 4.62% (4.0% + 0.62%)

## Withdrawals and Transfers
Silver Plus Saver offers higher withdrawal limits and improved transfer capabilities compared to Silver Saver. To make the most of these enhancements:
- Plan large withdrawals in advance to ensure smooth processing.
- Use scheduled transfers for recurring payments to maintain your target balance above $5,000.
- For unusually large or time-sensitive transfers, initiate earlier in the business day to reduce the risk of delays.

## Upgrading from Silver Saver
If you are moving up from Silver Saver:
- Confirm you can maintain at least $5,000 in Silver Plus Saver.
- Request an upgrade through your online banking or by contacting support. Your balances will begin earning at the Silver Plus Saver rates as soon as the upgrade is completed.

## How to Verify Your Current APY and Bonus
- In online banking, open the Silver Plus Saver account details to view:
  - Your current balance tier (below or above the tier 2 threshold)
  - Base APY for that tier (2.5% or 4.0%)
  - Any relationship APY bonus applied (e.g., 0.38%) 
- Review after any balance change or card status update to confirm your effective APY.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_002.json; id: doc_business_savings_accounts_silver_plus_saver_002 -->
## Silver Plus Saver vs Silver Saver Account: What is the difference?

## Key differences when you upgrade to Silver Plus Saver

### Monthly withdrawal allowance
- Silver Plus Saver provides up to 20 free withdrawals per month.
- This higher allowance is designed to support growing operational needs.
- If you exceed the free withdrawal allowance, standard excess-withdrawal handling applies per your account terms.

### Tier 2 eligibility threshold
- On Silver Plus Saver, you become eligible for the higher APY tier once your balance reaches $25,000.
- Hitting this threshold allows you to earn the elevated tier rate for the days your balance qualifies.
- Silver Saver uses a different threshold disclosed in that account’s terms; the Silver Plus Saver threshold above applies specifically to your upgraded account.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_003.json; id: doc_business_savings_accounts_silver_plus_saver_003 -->
## Silver Plus Saver Account: Relationship bonuses explained

## How the relationship bonus works
- When you qualify based on holding multiple eligible Rho-Bank products, your Silver Plus Saver APY receives an additive bonus of 0.025%.
- The relationship bonus is applied on top of the APY you earn from your balance tier.

### Applying the bonus to your account
- Eligibility is evaluated based on your relationship status with Rho-Bank.
- Once eligible, the 0.025% increment is added to the APY associated with your current tier for the period you qualify.
- If eligibility changes, the bonus adjusts prospectively.

### Fee considerations
- If you do not meet the minimum balance requirement, a monthly maintenance fee of $10.00 is assessed according to your account terms.
- The relationship bonus affects your APY; it does not change how the monthly maintenance fee is determined.

### Practical tips
- Periodically review your product holdings to ensure you continue to qualify for the relationship bonus.
- Monitor your balance relative to the minimum requirement so that any potential $10.00 does not reduce your interest gains, especially when the 0.025% is active.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_004.json; id: doc_business_savings_accounts_silver_plus_saver_004 -->
## Silver Plus Saver Account: Mobile banking and deposit limits

## Mobile check deposit limits
- You can deposit up to $7,500 per day using mobile check deposit.
- If you reach the daily limit, you can submit additional deposits on the next business day.

### Tips for successful mobile deposits
- Endorse checks appropriately before capture.
- Take photos in a well-lit area and ensure all corners are visible.
- Retain the original check until you confirm the deposit has posted.

## Transfers via mobile and online banking
- The maximum total you can transfer out per day is $15,000.
- This daily transfer cap applies across all same-day and scheduled transfers initiated on that day.

### Best practices
- If you plan multiple transfers in one day, track the cumulative total to stay within $15,000.
- For larger movements that exceed the daily cap, schedule transfers across multiple days.
- Use account alerts to confirm when a mobile deposit is accepted and when a transfer is submitted.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_005.json; id: doc_business_savings_accounts_silver_plus_saver_005 -->
## Silver Plus Saver Account: Transferring funds to external banks

## Standard external transfers (ACH)
- Transfers to external banks typically complete in 2 business days after submission.
- You can initiate transfers from your Silver Plus Saver account to any verified external account you have linked.

### How to transfer
- Link your external bank using a secure verification method.
- Choose the external account, enter the transfer amount, and submit the request.
- Track the status in your transfer activity until it shows completed.

## Domestic wire transfers
- For time-sensitive needs, you can send a domestic wire from your Silver Plus Saver account.
- An outgoing domestic wire carries a fee of 15.

### When to use which method
- Use a standard external transfer when timing is flexible and you prefer no wire fees.
- Use a domestic wire when you need funds delivered with priority and accept the 15.

### Troubleshooting
- If a transfer is delayed beyond 2 business days, verify recipient details and contact support with the transfer reference.
- For wires, confirm the beneficiary name and routing details before sending to avoid returns.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_006.json; id: doc_business_savings_accounts_silver_plus_saver_006 -->
## Silver Plus Saver Account: Same-day ACH and interest compounding

## Same-day ACH availability
- Same-day ACH is available for this account tier: Yes.

### How to request same-day ACH
- When scheduling an ACH transfer, select the same-day delivery option if available for your transfer type and destination.
- Ensure sufficient available funds before submission to avoid reversals.
- Monitor your transfer activity for confirmation that the same-day request was accepted.

## Interest compounding
- Interest on your Silver Plus Saver account is compounded daily.

### Practical tips
- If you anticipate frequent time-sensitive payments, enable notifications so you can choose same-day when it suits your cash flow.
- Keep your balance steady to maximize the benefits of interest compounded daily.

---

<!-- source: documents/doc_business_savings_accounts_silver_plus_saver_007.json; id: doc_business_savings_accounts_silver_plus_saver_007 -->
## Silver Plus Saver Account: Adding authorized users

## Access limits
- You can grant access to up to 4 authorized users on your Silver Plus Saver account.

## How to add authorized users
- Navigate to Account settings and open the user management or access control section.
- Select Add user and enter the individual’s full name and email address.
- Assign permissions appropriate to their role (for example, view-only or transacting permissions) and confirm.

### Best practices
- Review user permissions periodically to ensure access matches current responsibilities.
- Remove or downgrade access promptly when roles change.
- Maintain dual controls by separating approval and initiation permissions where appropriate, within the limit of 4.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_001.json; id: doc_business_savings_accounts_silver_saver_account_001 -->
## Silver Saver Account: Higher Interest Rates for Larger Balances

## How the higher APY tiers work

You earn a higher rate when your balance reaches the $25,000 threshold.

- Balances under $25,000: 2.5% APY
- Balances at or above $25,000: 4.0% APY

When your balance is at or above $25,000, the higher APY applies. If your balance falls below $25,000, the lower APY applies.

## Cardholder APY bonuses

If you hold an eligible Business Rewards Card, your APY increases by the corresponding bonus amount, added to the base tier rate:

- Business Silver Rewards Card: +0.1% APY
- Business Gold Rewards Card: +0.3% APY
- Business Platinum Rewards Card: +0.55% APY

Your APY = Base tier APY by balance + applicable card bonus.

## Quick reference: Combined APY by balance and card status

| Balance tier              | Base APY | With Business Silver Rewards Card | With Business Gold Rewards Card | With Business Platinum Rewards Card |
|--------------------------|----------|-----------------------------------|---------------------------------|--------------------------------------|
| Under $25,000            | 2.5% | 2.5% + 0.1% = 2.6% | 2.5% + 0.3% = 2.8% | 2.5% + 0.55% = 3.05% |
| $25,000 or more          | 4.0% | 4.0% + 0.1% = 4.1% | 4.0% + 0.3% = 4.3% | 4.0% + 0.55% = 4.55% |

## Examples

- $24,000 balance, no card: 2.5% APY → about $600 in interest over a full year.
- $26,000 balance, no card: 4.0% APY → about $1,040 in interest over a full year.
- $40,000 balance with a Business Gold Rewards Card: 4.0% + 0.3% = 4.3% APY → about $1,720 in interest over a full year.
- $100,000 balance with a Business Platinum Rewards Card: 4.0% + 0.55% = 4.55% APY → about $4,550 in interest over a full year.

## Tips to maintain the higher rate

- Keep a buffer above $25,000 to avoid brief dips that could move you into the lower APY tier.
- If you plan large withdrawals, consider timing deposits so your balance remains at or above $25,000.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_002.json; id: doc_business_savings_accounts_silver_saver_account_002 -->
## Silver Saver Account: Understanding the $25K Balance Threshold

## How the balance threshold affects your APY
- The higher tier applies when your qualifying balance meets or exceeds the threshold.
- During periods you qualify, your APY is 4.0% in accordance with the account’s interest calculation method.

## Coordinating with the maintenance fee waiver
- Maintaining a minimum daily balance of at least $10,000 waives the monthly maintenance fee.
- If you operate close to the threshold, keeping a buffer can help you retain eligibility for the waiver and higher APY tier simultaneously.

## Practical scenarios
- Temporary dips below the threshold may move you to a lower APY tier for the affected period; restoring the qualifying balance can return you to 4.0% thereafter.
- If you expect incoming funds, consider timing them so the deposit settles before the applicable evaluation point for the tier in your cycle.
- Keep an eye on large outgoing payments that might reduce your qualifying balance during a key evaluation period.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_003.json; id: doc_business_savings_accounts_silver_saver_account_003 -->
## Silver Saver Account: What Happens If I Exceed Withdrawal Limits?

## Your monthly limit and fees

| Item | Amount |
| --- | --- |
| Monthly free withdrawals | 6 |
| Fee for each excess withdrawal | $5.00 |

### After you reach the limit
- Each additional withdrawal in the same calendar month incurs a $5.00 charge at posting.
- The charge appears as a separate line item on your activity and statement.

### What typically counts as a withdrawal
- External transfers out
- ACH debits you authorize to other institutions
- ATM or in-branch cash withdrawals
- Internal transfers moving funds out of this account

### Ways to avoid excess withdrawal fees
- Consolidate multiple payments into a single transfer when appropriate.
- Use internal transfers only when necessary.
- Plan recurring payments to stay within 6 each month.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_004.json; id: doc_business_savings_accounts_silver_saver_account_004 -->
## Silver Saver Account: Maximizing Your Interest Earnings

## How interest is credited
- Interest is credited monthly.
- When your balance is below the threshold, earnings reflect 2.5%.

## Practical strategies
- Keep funds deposited for the entire monthly cycle whenever possible to maximize accrued interest.
- Schedule inflows early in your cycle so funds begin earning as soon as they are available.
- Avoid mid-cycle large outflows when feasible to help maintain a higher eligible balance.

## Ongoing monitoring
- Review posted interest after each monthly cycle and adjust cash management to stay in the most favorable tier.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_005.json; id: doc_business_savings_accounts_silver_saver_account_005 -->
## Silver Saver Account: Upgrading from Bronze Saver

## What changes when you upgrade
- A monthly maintenance fee of $5.00 applies.
- The fee is waived any month your minimum daily balance is at least $10,000.

## Before you request the upgrade
- Confirm your typical operating balance can consistently meet $10,000 to avoid the monthly fee.
- Review upcoming cash flows that could temporarily reduce your daily balance below $10,000.

## After the upgrade
- Monitor your first statement to verify the fee waiver when you maintain $10,000.
- If you see a fee assessed in a month you qualified for the waiver, contact support for a review.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_006.json; id: doc_business_savings_accounts_silver_saver_account_006 -->
## Silver Saver Account: Mobile banking and deposit limits

## Mobile check deposits
- Daily mobile deposit cap: $5,000.
- If a single item would exceed the cap, submit deposits across multiple days or use an alternative deposit method.

## Transfers from mobile and online
- Daily outbound transfer cap: $10,000.
- Multiple transfers on the same day are aggregated toward this cap.

## Tips if you hit a limit
- Schedule transfers on consecutive business days to complete larger movements.
- Submit deposits and transfers earlier in the day to help ensure they count toward the intended day’s limit.
- If your business needs regularly exceed these caps, contact support to discuss options.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_007.json; id: doc_business_savings_accounts_silver_saver_account_007 -->
## Silver Saver Account: Transferring funds to external banks

## Transfer options and timing
- Standard external bank transfers typically complete in 2 business days.
- Outgoing domestic wire transfers incur a fee of 20.

## Choosing the right method
- Use standard transfers when timing is flexible and cost sensitivity is high.
- Use a domestic wire when delivery speed and finality are priorities and the fee of 20 is acceptable.

## Scheduling and tracking
- Initiate transfers with enough lead time to accommodate 2 business days when using standard transfers.
- Monitor transfer status in your activity view and confirm receipt with the destination account if timing is critical.

---

<!-- source: documents/doc_business_savings_accounts_silver_saver_account_008.json; id: doc_business_savings_accounts_silver_saver_account_008 -->
## Silver Saver Account: Adding authorized users

## User limits and access
- You can add up to 3 authorized users on this account.
- Same-day ACH availability for this account tier is No.

## How to add an authorized user
- Open the user management section in your online banking.
- Enter the person’s details and assign appropriate permissions for their role.
- Review and confirm; the user will receive an invitation to set up access.

## Ongoing management
- Review user permissions periodically to align with current responsibilities.
- Remove or downgrade access promptly when roles change or access is no longer required.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_001.json; id: doc_buy_now_pay_later_bnpl_bronze_001 -->
## BNPL Bronze: How to Activate and Use Your Installment Plan

## Check availability
- Confirm that [value not available] is set to true in your account settings before you attempt to use BNPL Bronze at checkout.
- If you do not see BNPL Bronze during checkout, re-check that [value not available] is true.

## Activate BNPL Bronze
1. Open your account settings for Installment Plans.
2. Set [value not available] to true.
3. Save your changes and refresh your checkout session if you had one open.

## Use your installment plan at checkout
- Select the BNPL Bronze option during checkout.
- Review the payment schedule presented to you and confirm the authorization.
- Keep a valid payment method on file for scheduled charges.

## Verify activation before purchasing
- Start a small test checkout and ensure the BNPL Bronze option appears.
- If it does not, confirm [value not available] is true and try again.
- If issues persist, toggle [value not available] off and back on, then retry checkout.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_002.json; id: doc_buy_now_pay_later_bnpl_bronze_002 -->
## BNPL Bronze: Understanding Your $500 Credit Limit and Minimum Purchase Amount

## Credit limit
- Your maximum BNPL Bronze purchase limit is [value not available] [value not available].
- Transactions must be denominated in [value not available].

## Minimum purchase requirement
- The minimum eligible purchase amount is [value not available] [value not available]. Purchases below this amount are not eligible for BNPL Bronze.

## Eligibility guide
| Purchase amount (in [value not available]) | Eligible? | Why |
|---|---|---|
| < [value not available] | No | Below the minimum purchase amount |
| Between [value not available] and [value not available] | Yes | Within eligible range |
| > [value not available] | No | Exceeds the credit limit |

## Practical tips
- Keep your purchase at or above [value not available] and at or below [value not available] in [value not available].
- If you approach your limit, consider reducing the cart total or completing an existing plan before starting another.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_003.json; id: doc_buy_now_pay_later_bnpl_bronze_003 -->
## BNPL Bronze: 4 Installments Over 6 Weeks Explained

## Payment count and timing
- Number of installments: [value not available]
- Total term length: [value not available] days from purchase to final payment
- Installment interval: every [value not available] days

## Upfront charge at checkout
- An upfront portion equal to [value not available] of the purchase amount is charged at checkout.

## How the schedule aligns
- At purchase (Day 0): upfront charge of [value not available] is applied.
- Subsequent installments are scheduled approximately every [value not available] days.
- The final payment (installment [value not available]) is due by Day [value not available].

## Quick reference
| Milestone | Timing | What happens |
|---|---|---|
| Checkout | Day 0 | Upfront charge of [value not available] applied |
| Payment cycle | Every [value not available] days | Next installment is charged automatically |
| Final payment | By Day [value not available] | Installment [value not available] completes the plan |

## Notes
- The interval and total term determine the cadence and end date; actual charge times may vary slightly due to weekends or bank processing times.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_004.json; id: doc_buy_now_pay_later_bnpl_bronze_004 -->
## BNPL Bronze: Interest-Free Payments and Upfront Charge Percentage

## Interest on your plan
- The annual interest rate applied to BNPL Bronze balances is [value not available].
- An interest rate shown as zero indicates no interest accrues on your installment balance.

## Upfront charge percentage at checkout
- The upfront charge is [value not available] of the purchase amount, collected immediately at checkout.

## How to interpret this
- Upfront charge (at checkout) = Purchase amount × [value not available].
- The remaining purchase amount is scheduled over the subsequent installments without interest based on [value not available].

## Practical tips
- Ensure sufficient funds for the upfront amount equal to [value not available] of the total purchase.
- Because the rate is [value not available], the cost of financing is not increased by interest when you pay on time.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_005.json; id: doc_buy_now_pay_later_bnpl_bronze_005 -->
## BNPL Bronze: Late Fees, Maximum Late Charges, and How to Avoid Them

## Late fee policy
- Late fee per missed installment: $[value not available] (USD)
- Maximum total late fees per plan: $[value not available] (USD)

## How late fees accrue
- Each missed or unpaid installment can trigger a $[value not available] charge.
- Late fees stop accruing once the total reaches $[value not available] for that plan.
- Example: If you miss three installments, late fees may total 3 × $[value not available], but never more than $[value not available].

## How to avoid late fees
- Track due dates and schedule payments before the due time.
- Keep a valid, funded payment method on file.
- Pay as soon as possible if you miss a due date to reduce additional late fee exposure.
- If you anticipate difficulty paying, make a partial payment early to reduce potential late charges.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_006.json; id: doc_buy_now_pay_later_bnpl_bronze_006 -->
## BNPL Bronze: Eligible Purchases and Allowed Shopping Channels

## Allowed sales channels
- BNPL Bronze can be used only on the following channels: `[value not available]`.
- If a merchant's checkout does not operate on one of these channels, BNPL Bronze will not be available.

## Minimum purchase threshold
- The minimum per-transaction amount required to use BNPL Bronze is $[value not available] (USD).

## How to confirm eligibility at checkout
- Check that the merchant's checkout indicates one of the allowed channels listed above.
- Verify that your cart total meets or exceeds $[value not available].
- If the BNPL Bronze option does not appear, reduce any excluded items or switch to an allowed channel (if available).

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_007.json; id: doc_buy_now_pay_later_bnpl_bronze_007 -->
## BNPL Bronze: Managing Multiple Active Plans on Your Account

## Maximum concurrent plans
- You can maintain up to [value not available] active BNPL Bronze plans at the same time.

## Opening a new plan
- If you already have [value not available] active plans, you will not be able to start another BNPL Bronze plan until at least one plan is completed or closed.

## Management tips
- Stagger start dates to keep your active plan count below [value not available].
- Before a large purchase, confirm how many active plans you currently have to avoid checkout declines.
- Closing an existing plan frees one of the [value not available] available slots for a new purchase.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_bronze_008.json; id: doc_buy_now_pay_later_bnpl_bronze_008 -->
## BNPL Bronze: Product Details, Terms, and Key Limits in USD

## Summary of key terms
| Item | Value |
|---|---|
| Product code | [value not available] |
| Credit limit | [value not available] [value not available] |
| Minimum purchase amount | [value not available] [value not available] |
| Number of installments | [value not available] |
| Total term (days) | [value not available] |
| Installment interval (days) | [value not available] |
| Interest rate (annualized) | [value not available] |
| Late fee per missed installment | [value not available] [value not available] |
| Max late fees per plan | [value not available] [value not available] |
| Merchant fee percentage | [value not available] |
| Currency | [value not available] |
| Max active plans per customer | [value not available] |

## Notes
- All BNPL Bronze transactions and limits are denominated in [value not available].
- Installment timing is defined by the total term of [value not available] days and an interval of [value not available] days.
- Late fees cannot exceed [value not available] [value not available] per plan.
- Merchants are charged [value not available] on transaction volume processed under this product.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_001.json; id: doc_buy_now_pay_later_bnpl_diamond_001 -->
## BNPL Diamond: Eligibility Segments and Minimum Spend Requirements Explained

## Eligibility segments
- Your account must be classified under the eligible segment: HIGH_SPEND_RETAIL.
- Segment classification is based on your customer profile and historical usage patterns.

## Minimum average monthly spend requirement
- You must maintain an average monthly spend of at least $502500.00 over the evaluation period.
- Both card and account spend may be considered, provided those transactions settle within the evaluation period.

### How your spend is evaluated
- We calculate your average by summing settled transactions over the evaluation period and dividing by the number of months.
- Reversals, refunds, and chargebacks reduce the calculated average.
- If your average falls below $502500.00, you will not meet the spend criterion for the period.

### Quick checklist before you proceed
- Confirm your current segment is HIGH_SPEND_RETAIL.
- Verify your average monthly spend meets or exceeds $502500.00.
- Ensure recent adjustments (refunds or credits) have been accounted for in your average.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_002.json; id: doc_buy_now_pay_later_bnpl_diamond_002 -->
## BNPL Diamond: Enterprise Revenue Criteria and High-Limit Qualification

## Minimum annual revenue for enterprise qualification
- Enterprise applicants must demonstrate annual revenue of at least $50125000.00.
- Revenue is assessed using current, verifiable financial statements for the most recent fiscal period.

### What to prepare for revenue verification
- Audited or reviewed financial statements covering the full fiscal year.
- Management accounts if the fiscal year-end is older than six months.
- Bank statements or tax filings that corroborate figures shown in the statements.

## High-limit qualification
- Your total outstanding balance across all BNPL Diamond plans cannot exceed $2505000.00.
- Even if you meet the revenue threshold, new plan requests may be reduced or declined if they would cause you to surpass $2505000.00.

### Practical guidance
- Keep recent statements ready to confirm you meet or exceed $50125000.00.
- Before requesting a new plan, check your current outstanding balance to ensure capacity remains under $2505000.00.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_003.json; id: doc_buy_now_pay_later_bnpl_diamond_003 -->
## BNPL Diamond: Understanding Your Maximum BNPL Limit and Concurrent Plans

## Your overall BNPL cap
- The total outstanding balance across your BNPL Diamond plans must remain at or below $2505000.00.
- Capacity for new plans equals $2505000.00 minus your current outstanding principal balance.

## Concurrent plan cap
- You may keep up to 25 active BNPL Diamond repayment plans at any given time.
- A new plan will be declined if it causes your active plans to exceed 25 even if you are under $2505000.00.

### How approvals are evaluated
- A plan request is reviewed against both criteria:
  - Total outstanding after adding the new plan must be ≤ $2505000.00.
  - Total number of active plans must be ≤ 25.

### Managing within your caps
- Pay down existing plan balances to free up capacity under $2505000.00.
- Close fully repaid plans to free a slot under the 25 cap.
- When scheduling new purchases, consider both your remaining monetary capacity and the number of available plan slots.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_004.json; id: doc_buy_now_pay_later_bnpl_diamond_004 -->
## BNPL Diamond: 12-Month Standard Term and Flexible Repayment Options

## Standard term
- If you do not choose a custom schedule, your plan defaults to a 12-month repayment term.

## Flexible term range
- You may select a custom term between 7 and 18 months, in whole-month increments.

### Term summary
| Option | Allowed length (months) |
| --- | --- |
| Standard term | 12 |
| Flexible term | 7 to 18 |

### Choosing your term
- Align the term with your cash flow forecast and purchasing cycle.
- Longer terms reduce monthly installment amounts but extend the repayment horizon.
- If no selection is made at setup, the plan proceeds at 12 months.

### Implementation notes
- Your installment schedule is calculated at plan creation based on the selected term length.
- Changing the term after activation may not be available; choose carefully during setup.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_005.json; id: doc_buy_now_pay_later_bnpl_diamond_005 -->
## BNPL Diamond: APR, Introductory Interest-Free Period, and Late Payment Fees

## Standard APR
- A standard APR of 12.49% applies to outstanding BNPL Diamond balances as set out in your plan documentation.
- Interest begins to accrue after any applicable introductory period ends.

## Introductory interest-free period
- Purchases may be interest-free for 3 months from plan start.
- If 3 is 0, interest accrues from the plan start date.
- After the interest-free window ends, the then-outstanding principal is subject to 12.49%.

## Late payment fees
- If an installment is overdue, a fee equal to 2.5% of the overdue installment amount is applied.
- Example calculation: Late fee = Overdue installment × 2.5%.
- Late fees may be assessed per missed due date until the overdue amount is cured.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_006.json; id: doc_buy_now_pay_later_bnpl_diamond_006 -->
## BNPL Diamond: Integrating with Accounting Tools and Supported Platforms

## Integration type
- BNPL Diamond supports API integration for eligible customers.

## Supported platforms
- Direct connections are available for: QUICKBOOKS_XERO_SAP_NETSUITE.

### Setup steps
1. Confirm your platform is listed under QUICKBOOKS_XERO_SAP_NETSUITE.
2. Enable the API connection in your accounting environment and authorize access as prompted.
3. Map accounts for plan principal, repayments, and adjustments so entries post to the correct ledgers.

### Data you can sync
- Plan creation and schedule details for new BNPL Diamond plans.
- Periodic repayment entries and adjustments related to your plans.
- Reconciled statuses to keep your ledgers aligned with actual repayments.

### Troubleshooting tips
- If your platform is not included in QUICKBOOKS_XERO_SAP_NETSUITE or API is NONE, export or manual posting may be required.
- Verify user permissions in your accounting system if you encounter authentication or posting errors.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_007.json; id: doc_buy_now_pay_later_bnpl_diamond_007 -->
## BNPL Diamond: Concierge Dispute Support, Response Times, and What to Expect

## Availability
- Dedicated concierge dispute support enabled: Yes.

## Response times
- When concierge support is enabled, you can expect an initial response within 36 hours from first contact.

## What to expect during a dispute
- Triage and acknowledgement: You receive confirmation of receipt within the target window and a case reference.
- Documentation request: You are guided on the exact evidence required and how to submit it securely.
- Case handling: A specialist manages outreach to counterparties and provides periodic status updates.
- Resolution: You receive a written outcome and next steps, including any credits or adjustments when applicable.

## If concierge support is not enabled
- Your dispute is routed through the standard support workflow, and the 36 target does not apply.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_diamond_008.json; id: doc_buy_now_pay_later_bnpl_diamond_008 -->
## BNPL Diamond: How to Apply, Get Approved, and Start Using Your Plan

## Eligibility checks
- Confirm that your account is categorized under the eligible segment: HIGH_SPEND_RETAIL.
- Verify your average monthly spend over the evaluation period meets or exceeds $502500.00.
- If applying as an enterprise, ensure your annual revenue is at least $50125000.00.

## Apply
1. Submit your application with your current business and contact details.
2. Provide documentation supporting your segment classification and spend level; enterprise applicants should include revenue proof meeting $50125000.00.
3. Review and accept the plan terms presented during the application flow.

## Approval and activation
- Upon approval, your plan will default to a 12-month term unless you select a different permitted term during setup.
- You will receive a confirmation with your repayment schedule and first installment due date.

## Start using your plan
- Allocate eligible purchases to your approved plan during checkout or within your account.
- Monitor your installment schedule and upcoming due dates to keep your plan in good standing.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_001.json; id: doc_buy_now_pay_later_bnpl_gold_001 -->
## BNPL Gold: How to Apply and Get Started

## What you need before you apply
- Business details and ownership information
- Verification documents as requested during the application flow
- A primary email and mobile number for account communications

## How to apply
1. Start a BNPL Gold application from your account.
2. Enter required business and financial information.
3. Review and confirm disclosures.
4. Submit your application for review.

## Approval and your starting limit
- If approved, your initial BNPL Gold credit limit will fall between [value not available] and [value not available].
- You can begin using BNPL Gold once you accept your agreement.

## Get started with your first plan
- The standard repayment term for plans created under BNPL Gold is [value not available] months.
- You receive an introductory promotional APR of [value not available] for the first [value not available] days from plan start.
- After the introductory period ends, the standard APR [value not available] applies to any remaining balance on the plan.

## Tips for a smooth first purchase
- Confirm your available credit before checkout to ensure your purchase fits within your approved limit.
- Review your plan schedule at creation so you know your monthly payment amount and timing.
- Keep contact and billing information current so you receive payment reminders and statements.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_002.json; id: doc_buy_now_pay_later_bnpl_gold_002 -->
## BNPL Gold: Credit Limits and Eligibility Explained

## Credit limit range
- Your BNPL Gold credit limit is set within a range of [value not available] to [value not available].
- The specific limit you receive is determined during application review and may be adjusted over time based on account performance.

## How limits work
- Your available credit decreases as you create plans and increases as you make payments.
- Larger purchases may require more available credit; ensure your available amount covers the full transaction at checkout.

## Eligibility
- Customer segment eligible: [value not available].
- Business registration required: [value not available].

## Reviewing or adjusting your limit
- You can request a limit review after maintaining on-time payment history.
- Any change to your limit will be communicated to you before it takes effect.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_003.json; id: doc_buy_now_pay_later_bnpl_gold_003 -->
## BNPL Gold: Understanding Your 0% Intro APR and Standard APR

## Your introductory APR
- A promotional APR of [value not available] applies during the introductory period.
- The introductory period lasts for [value not available] days from the start of your plan.

## When the standard APR begins
- After day [value not available], any remaining balance on the plan accrues interest at the standard APR of [value not available].

## Timing tips
- Review the plan start date so you know exactly when the [value not available]-day window ends.
- Monitor your balance and payments during the intro period if you aim to minimize interest once [value not available] applies.

## Statements and visibility
- Your statements and plan details will display the promotional period and the date the standard APR takes effect for each plan.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_004.json; id: doc_buy_now_pay_later_bnpl_gold_004 -->
## BNPL Gold: Using Auto-Debit and Setting Your Payment Date

## Check your auto-debit status
- Auto-debit currently enabled: [value not available].

## What auto-debit covers
- If enabled, auto-debit will attempt to collect at least the minimum payment amount, calculated as [value not available] of your outstanding balance (or the billed minimum, if higher).

## Your scheduled auto-debit day
- Auto-debit attempts are scheduled for the [value not available] of each month.

## How to manage auto-debit
- Turn auto-debit on or off from your payment settings at any time before the next scheduled attempt.
- If you make a manual payment before the scheduled date, auto-debit will only collect any remaining minimum due.

## Best practices
- Ensure sufficient funds are available on or before the [value not available].
- If you prefer a different timing, adjust the scheduled day ahead of the next cycle.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_005.json; id: doc_buy_now_pay_later_bnpl_gold_005 -->
## BNPL Gold: Transaction Size Limits and Purchase Eligibility

## Purchase amount requirements
- To finance a transaction with BNPL Gold, the amount must be at least [value not available] and no more than [value not available].

## How eligibility is evaluated at checkout
- The authorized amount at the time of purchase is used to determine if the transaction meets the size requirements.
- If the final settled amount exceeds [value not available] or falls below [value not available], the transaction may not be eligible for financing.

## Tips for successful checkout
- Confirm your cart total, including taxes and fees, before selecting BNPL Gold.
- If your purchase is just below [value not available], adding additional eligible items may help you meet the minimum threshold.
- For larger purchases, ensure sufficient available credit and that the total does not exceed [value not available].

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_006.json; id: doc_buy_now_pay_later_bnpl_gold_006 -->
## BNPL Gold: Repayment Terms, Monthly Installments, and Plan Limits

## Standard repayment term
- Each BNPL Gold plan follows a standard term of [value not available] months.
- Payments are due monthly for the duration of the plan.

## Monthly installments
- Your installment schedule is generated at plan creation and spreads payments across [value not available] months.
- You can review the dates and amounts for each installment in your plan details.

## Plan limits per customer
- You can maintain up to [value not available] active BNPL Gold plans at the same time.
- Creating a new plan may require closing existing plans if you are at the active plan limit.

## Staying on track
- Monitor upcoming installment dates and amounts so you can plan cash flow across all active plans.
- Making payments on time helps keep all plans in good standing and preserves access to new plans within your limit.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_007.json; id: doc_buy_now_pay_later_bnpl_gold_007 -->
## BNPL Gold: Late Fees, Minimum Payments, and Avoiding Penalties

## Late fees
- If the minimum payment is not received by the due date, a late fee of [value not available] may be charged.

## Minimum payments and auto-debit
- When auto-debit is enabled, we attempt to collect at least [value not available] of your outstanding balance toward the minimum due.
- Auto-debit status: [value not available].
- Scheduled auto-debit attempt day: [value not available] of each month.

## How to avoid penalties
- Pay at least the minimum amount by the due date to avoid the [value not available] late fee.
- If you rely on auto-debit, verify sufficient funds before the [value not available].
- If auto-debit is disabled or an attempt fails, make a manual payment promptly to avoid fees.

## If you anticipate difficulty paying
- Make a partial payment as early as possible to reduce the remaining minimum due.
- Review your payment settings and consider enabling auto-debit to help prevent missed payments.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_gold_008.json; id: doc_buy_now_pay_later_bnpl_gold_008 -->
## BNPL Gold: Business Eligibility and Using BNPL for Your Company

## Business eligibility
- Eligible customer segment: [value not available].
- Business registration required: [value not available].

## Using BNPL for company purchases
- Use BNPL Gold for qualified business expenses that align with your approved credit limit and account terms.
- Keep business profiles and billing information current so purchases and statements reflect your company details.
- Maintain internal records for each financed purchase to support accounting and reimbursement workflows.

## Best practices
- Assign a responsible administrator to review upcoming installments and manage payment settings.
- Align purchase timing with your cash flow forecasts to maximize the benefit of your plan schedules.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_001.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_001 -->
## BNPL Management Dashboard: Viewing Your Total Active BNPL Plans and Balances

## Where to find your totals
- Active BNPL plans: The dashboard displays the total count as [value not available].
- Outstanding BNPL balance: The aggregate outstanding principal across all active plans appears as [value not available].

### What these totals include
- [value not available] counts only plans that are currently open and billable.
- [value not available] reflects principal not yet repaid, shown in your account currency. It is an aggregate across all plans included in the active view.

### How to reconcile what you see
- If a recent payment was made, the value of [value not available] may update after the payment posts.
- If you expect more plans to appear, confirm that you are viewing active plans and that no filters are hiding them.

### Practical tips
- Use the totals to gauge short-term exposure and confirm that individual plan balances sum to [value not available].
- If the totals change unexpectedly, review recent payments or plan status changes that may have adjusted the count [value not available].

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_002.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_002 -->
## BNPL Management Dashboard: Tracking Overdue Plans and Due Dates

## Monitoring overdue plans
- Overdue count: The dashboard shows the number of plans with at least one overdue installment as [value not available]. Use this to prioritize follow-up.

## Earliest upcoming due date
- The earliest upcoming installment due date across all active plans is shown as [value not available]. This date helps you focus on the next required payment.

## Visual highlighting of overdue plans
- If [value not available] is true, overdue plans are visually emphasized (for example, with color or badges) to make them easy to spot.
- If [value not available] is false, overdue plans appear without special emphasis; use the overdue count and status columns to identify them.

### Workflow suggestions
- Start by reviewing the overdue count [value not available].
- Then scan for items due on or before [value not available] and take action to minimize additional overdue items.
- If highlighting is disabled, consider sorting or filtering by status to quickly surface overdue entries.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_003.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_003 -->
## BNPL Management Dashboard: Using Date Range Filters to See Upcoming Payments

## Select and confirm your date range
- Current date range filter: [value not available]. This setting controls which upcoming installments are shown.

## How the view responds
- When you adjust [value not available], the dashboard refreshes to include only installments with due dates inside the selected window.
- For context, the earliest upcoming installment across all active plans is [value not available]. If your filter excludes this date, you may not see that installment in the list.

### Tips for effective filtering
- Use shorter ranges to plan weekly cash needs and longer ranges to anticipate monthly obligations.
- If the list appears empty, expand [value not available] to include more future dates.
- To verify you are capturing near-term items, ensure the filter includes or extends beyond [value not available].

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_004.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_004 -->
## BNPL Management Dashboard: Including or Excluding Closed BNPL Plans

## Control the visibility of closed plans
- Inclusion setting: When [value not available] is true, the dashboard includes closed or fully repaid plans in the list and related visualizations.
- When [value not available] is false, the view contains only active plans, reducing clutter for in-progress tracking.

### Reasons to include closed plans
- Review historical repayment patterns.
- Export a complete record for audits or internal reporting without leaving the dashboard context.

### Reasons to exclude closed plans
- Focus on current obligations without distraction.
- Improve performance and readability when working with a large portfolio.

### Practical guidance
- Toggle [value not available] based on your current task: enable for retrospective analysis; disable for day-to-day operations.
- When included, closed plans should be clearly labeled as closed to avoid confusion with active obligations.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_005.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_005 -->
## BNPL Management Dashboard: How Early-Payment Rewards Work and When They Apply

## Check eligibility status
- Early-payment rewards enabled: [value not available]. If this is not enabled, early payments will not generate rewards.

## Timing requirement
- Minimum days early required: [value not available] days before the installment’s scheduled due date.

### How the rule is applied
- A payment qualifies for a reward only when both of the following are true:
  - [value not available] is true at the time of posting, and
  - The payment posts at least [value not available] days prior to the scheduled due date for that installment.

### Practical tips
- Schedule payments to post no later than the cutoff defined by [value not available]. Allow time for processing to ensure the posting date meets the requirement.
- If a payment posts fewer than [value not available] days before the due date, it will be treated as an on-time or early-but-non-qualifying payment without reward.
- If eligibility changes, confirm that [value not available] remains true through the payment posting date.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_006.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_006 -->
## BNPL Management Dashboard: Understanding Reward Types, Rates, and Maximum Amounts

## Reward type
- The dashboard displays the reward type as [value not available]. This indicates the basis used to compute the reward (for example, whether it applies to principal or the payment amount).

## Reward rate
- The applicable rate is shown as [value not available]. This percentage is applied to the qualifying amount as defined by [value not available].

## Maximum per plan
- Rewards are capped per plan at [value not available]. Once this cap is reached for a plan, no additional reward accrues for that plan.

### Calculation sequence
1. Identify the qualifying amount according to [value not available].
2. Multiply the qualifying amount by [value not available] to determine the preliminary reward.
3. Apply the cap: if the cumulative reward for the plan would exceed [value not available], limit the reward so the plan’s total does not surpass the maximum.

### What to verify on the dashboard
- Confirm that the shown rate [value not available] matches your program terms.
- Check remaining headroom relative to [value not available] when planning additional early payments.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_007.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_007 -->
## BNPL Management Dashboard: Viewing Projected Early-Payment Rewards

## Displaying the projection
- Show projected rewards total: [value not available]. When true, the dashboard displays the aggregated projection for eligible early payments.

## Interpreting the total
- Projected total across all active plans: [value not available]. This figure reflects current schedules and eligibility assumptions and will update if plan details or payment timing change.

### Practical use
- Use the projection to estimate near-term incentive value and to prioritize which installments to pay early.
- If [value not available] is false, enable it to see the consolidated projection, or review per-plan details to infer potential rewards.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_management_dashboard_008.json; id: doc_buy_now_pay_later_bnpl_management_dashboard_008 -->
## BNPL Management Dashboard: Sorting and Highlighting Plans for Better Tracking

## Sorting your plans
- Primary sort order: [value not available]. This determines how plans are arranged (for example, by due date, balance, or status) to surface the most relevant items first.
- Adjust the sort to align with your workflow—for instance, set [value not available] to prioritize near-term due dates during cash planning, or to larger balances when managing exposure.

## Highlighting overdue plans
- Overdue highlighting setting: [value not available]. If true, overdue plans are visually emphasized to draw attention; if false, they appear without special styling.

### Tips for better tracking
- Combine a due-date-oriented [value not available] with [value not available] set to true to quickly identify urgent items.
- When reviewing historical trends rather than urgent tasks, consider a balance-based [value not available] and disable highlighting for a cleaner view.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_001.json; id: doc_buy_now_pay_later_bnpl_platinum_001 -->
## BNPL Platinum: How to Activate 6-Month Financing on Your Account

## Before you start
- Ensure your account is eligible to use BNPL Platinum 6‑month financing.
- Activation is complete only when your account indicator shows [value not available] = true.

## Activate 6‑month financing
1. Sign in to your account and open Settings.
2. Navigate to Financing > BNPL Platinum.
3. Select Activate 6‑Month Financing and review the terms.
4. Confirm activation.

### Confirm activation status
- Return to Financing > BNPL Platinum and verify the status flag displays [value not available] = true.
- If you manage multiple accounts or cards, confirm you are viewing the correct account’s status indicator.

## Post‑activation checks
- Initiate a test checkout with an eligible purchase amount to ensure the 6‑month financing option is offered.
- If the option does not appear, recheck that the status shows [value not available] = true and refresh your session.

## Troubleshooting
- If the status does not update to [value not available] = true after activation, sign out and sign back in, or clear your app/browser cache.
- Verify you accepted the terms during activation; incomplete acceptance will prevent the status from updating.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_002.json; id: doc_buy_now_pay_later_bnpl_platinum_002 -->
## BNPL Platinum: Understanding Your 6-Month Financing Term

## Term length
- Your BNPL Platinum financing term is [value not available] months.

## How the term works
- The term begins when the financed purchase posts to your account.
- Your balance amortizes over [value not available] monthly installments. Each installment includes principal and any accrued interest.
- Your monthly due date remains consistent throughout the [value not available]‑month schedule unless adjusted by your account settings.

## Timeline at a glance
- Month 1: First installment due after the purchase posts.
- Months 2 to [value not available] − 1: Regular monthly installments continue.
- Month [value not available]: Final installment; paying this completes the plan if no additional charges are outstanding.

## Making payments during the term
- Paying more than the minimum in any month reduces the outstanding principal and can reduce total interest over the [value not available]‑month period.
- If you add additional financed purchases later, each will have its own schedule; track each plan’s remaining months separately.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_003.json; id: doc_buy_now_pay_later_bnpl_platinum_003 -->
## BNPL Platinum: How Your Variable APR Is Calculated (Indexes and Margins Explained)

## Components of your variable APR
- Reference index: [value not available]
- Fixed margin: [value not available]
- Program APR range: [value not available] to [value not available]

## Calculation formula
- Your variable APR is calculated as: Current [value not available] + [value not available].
- If the result falls below [value not available] or above [value not available], it is bounded to that range.

## How changes to the index affect you
- When the [value not available] moves up or down, your variable APR adjusts by the same amount, subject to the floor and ceiling of [value not available] and [value not available].
- Adjustments typically apply to new billing cycles; consult your statement for the effective date of any change.

## Example workflow (no numbers)
1. Retrieve the latest published [value not available].
2. Add the fixed [value not available] to determine the preliminary APR.
3. Compare the result to [value not available] and [value not available]; if outside the range, set it to the nearest bound.
4. The resulting APR applies to interest calculations for the relevant cycle.

## Key takeaways
- Your margin [value not available] does not change over time, while the [value not available] can change.
- The APR you experience will always remain between [value not available] and [value not available].

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_004.json; id: doc_buy_now_pay_later_bnpl_platinum_004 -->
## BNPL Platinum: Minimum and Maximum Purchase Amounts for Financing

## Eligibility thresholds
- Minimum amount eligible for financing: [value not available]
- Maximum amount eligible for financing: [value not available]

## How eligibility is evaluated
- Eligibility is determined using the final settled transaction amount.
- Transactions below [value not available] or above [value not available] will not present the BNPL Platinum option at checkout.

## Practical tips
- If taxes, fees, or shipping push the settled amount above [value not available], the purchase will be ineligible.
- If a discount reduces the settled amount below [value not available], the purchase will be ineligible.
- Verify the final amount before confirming financing to ensure it remains within the eligible range.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_005.json; id: doc_buy_now_pay_later_bnpl_platinum_005 -->
## BNPL Platinum: Purchase Protection Coverage, Limits, and Eligibility Window

## Coverage overview
- Reimbursement rate: [value not available] of the covered loss amount.

## Limits
- Per‑item maximum: [value not available]
- Annual maximum (per account, per calendar year): [value not available]

## Eligibility window
- You must submit your claim within [value not available] days of the purchase date for the item to be eligible.

## How claim amounts are determined
- The reimbursed amount is calculated as the covered loss multiplied by [value not available], capped at the lesser of:
  - [value not available] per item, and
  - The remaining annual limit within [value not available].

## Multiple items and annual cap
- Each item is subject to the per‑item cap of [value not available].
- The total paid across all approved purchase protection claims in a calendar year will not exceed [value not available].

## Timing reminders
- Only items purchased within the past [value not available] days are eligible to be considered.
- Submit required documentation promptly so your claim can be reviewed before you approach the annual cap.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_006.json; id: doc_buy_now_pay_later_bnpl_platinum_006 -->
## BNPL Platinum: Late Fees, Due Dates, and How to Avoid Charges

## Late fee
- A fixed late fee of [value not available] is charged when the minimum installment payment is not received by the due date.

## Due dates
- Your due date is shown in your account for each installment. Payments must be received by that date to avoid the late fee.
- Electronic payments can take time to post; submit payments early enough to ensure receipt by the due date.

## How to avoid late charges
- Set payment reminders several days before each due date.
- Schedule autopay for at least the minimum installment to run a few days ahead of the due date.
- After submitting a payment, verify it has posted before the due date and retains a posted status.
- If you change payment methods close to the due date, confirm the new method is active and funded before initiating payment.

## If a late fee is assessed
- Paying promptly after a missed due date prevents additional late fees on subsequent installments.
- Review your upcoming schedule and consider adjusting autopay timing to avoid future charges.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_007.json; id: doc_buy_now_pay_later_bnpl_platinum_007 -->
## BNPL Platinum: Prepayment Rules, Penalties, and Paying Off Early

## Can you prepay?
- You may prepay your BNPL Platinum balance when [value not available] is true.

## Penalties (if applicable)
- If a penalty applies, it is assessed at [value not available] of the outstanding BNPL Platinum balance at the time of early payoff.

## Ways to prepay
- Make a principal‑only extra payment at any time to reduce your outstanding balance.
- Pay the full remaining balance to retire the plan early; any applicable penalty would be calculated using [value not available].

## What to expect after prepayment
- Extra payments reduce remaining principal and the interest that would otherwise accrue.
- After a full payoff, your remaining scheduled installments should drop to zero once the payment posts; check your account to confirm closure.

## Tips for a smooth early payoff
- Verify your current outstanding balance before submitting a full payoff.
- Allow time for payments to post before your next installment due date to avoid inadvertent late fees on the scheduled installment.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_platinum_008.json; id: doc_buy_now_pay_later_bnpl_platinum_008 -->
## BNPL Platinum: Determining Your APR Range Based on Credit Tier

## Your APR range
- Your assigned BNPL Platinum APR will fall between [value not available] and [value not available].

## How credit tier influences placement in the range
- Highest credit tiers generally receive APRs closer to [value not available].
- Mid tiers typically fall in the middle of the range.
- Lowest eligible tiers generally receive APRs closer to [value not available].

## What you can do
- Review your assigned APR in your account after approval to see where it sits within the [value not available]–[value not available] range.
- Improvements in your credit standing over time may help you qualify for a better tier in future applications.

## Interpreting the range
- The range defines the minimum and maximum possible APRs available under the program; your individual APR will be somewhere within [value not available] to [value not available] based on your credit tier at the time of approval.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_001.json; id: doc_buy_now_pay_later_bnpl_silver_001 -->
## BNPL Silver: How to Enable Buy Now, Pay Later on Your Account

## Before you begin
- Confirm your product configuration shows [value not available] = true. If it is false, request that an administrator enable BNPL Silver for your product.
- If [value not available] is true, you must complete a one-time soft credit check during activation.

## Steps to enable on your account
1. Open Settings > Payments > BNPL Silver.
2. Select Enable BNPL Silver.
3. If prompted and [value not available] is true, review the disclosure and submit the soft credit check.
4. Confirm the activation summary and save.

## Verify enablement
- Status should display Active and [value not available] should remain true in your product configuration.
- You will see BNPL Silver as a payment option at checkout for eligible transactions.

## Troubleshooting activation
- If the toggle is disabled, check that [value not available] is true for your product tier.
- If activation stops at verification, confirm that the soft credit check was completed when [value not available] is true.
- If issues persist, retry after a few minutes or contact support with the timestamp of your last attempt.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_002.json; id: doc_buy_now_pay_later_bnpl_silver_002 -->
## BNPL Silver: Eligible Purchase Amounts and Transaction Limits

## Purchase eligibility thresholds
- A transaction qualifies when the final authorized amount is between [value not available] and [value not available] (inclusive), in your account currency.

## Limits at a glance
| Threshold | Amount |
|---|---|
| Minimum eligible purchase | [value not available] |
| Maximum eligible purchase per transaction | [value not available] |

## How the limit is applied
- The eligibility check uses the total at authorization, including taxes, fees, and discounts applied at checkout.
- Partial captures: if the initial authorization exceeds [value not available], the transaction is not eligible even if the final capture is lower.
- Split tenders: only the portion routed to BNPL Silver must fall within [value not available] and [value not available].

## Tips
- If your cart total is below [value not available], add eligible items or use another payment method.
- For carts above [value not available], consider paying down part of the total before selecting BNPL Silver.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_003.json; id: doc_buy_now_pay_later_bnpl_silver_003 -->
## BNPL Silver: Choosing Your Installment Term and Payment Frequency

## Term selection
- Choose an installment plan up to a maximum of [value not available] months.
- Shorter terms reduce the repayment horizon; longer terms approach the [value not available] cap.

## Payment frequency
- Installments are scheduled on a [value not available] basis for the duration of your selected term.

## How to choose the right term
- If you prefer faster payoff and fewer reminders, select fewer months than [value not available].
- If you need smaller periodic payments, choose a term closer to [value not available] while keeping the [value not available] cadence in mind.

## Scheduling details
- The first installment is scheduled on the next available date per the [value not available] cadence after your purchase is approved.
- Subsequent installments follow the same [value not available] schedule until the plan completes.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_004.json; id: doc_buy_now_pay_later_bnpl_silver_004 -->
## BNPL Silver: Interest, Processing Fees, and Total Cost Explained

## Cost components
- Interest (when applicable): [value not available] APR applied to your financed balance.
- Processing fee: [value not available] of the purchase amount, charged upfront.
- Late payment fee: [value not available] charged per installment that becomes past due.

## How we calculate your total
1. Processing fee: Purchase amount × [value not available].
2. Finance charge (when interest applies): Purchase amount × [value not available] × (term_months ÷ 12). For daily accrual, the daily rate is [value not available] ÷ 365 and is applied to the outstanding principal each day.
3. Total cost at checkout: Purchase amount + processing fee. If interest applies, total repayment = purchase amount + processing fee + estimated finance charge.
4. Late fees: If an installment is not paid by its due date, add [value not available] for each affected installment.

## Quick estimator (illustrative)
- Processing fee example: If your purchase is A, fee ≈ A × [value not available].
- Interest example: For a term of T months, estimated interest ≈ A × [value not available] × (T ÷ 12), assuming simple pro‑rata estimation.

## Notes
- The precise finance charge may differ from the rough estimator based on posting dates and actual outstanding principal.
- Late fees [value not available] are avoidable by paying on or before the due date.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_005.json; id: doc_buy_now_pay_later_bnpl_silver_005 -->
## BNPL Silver: Soft Credit Checks, Providers, and Inquiry Limits

## Requirement
- Activation and certain transactions will prompt a soft credit check only if [value not available] is true.

## Provider
- Soft inquiries are performed through [value not available].

## Inquiry limits
- You may complete up to [value not available] BNPL Silver soft credit checks per calendar month.
- After reaching [value not available], additional attempts are blocked until the next month begins.

## Managing attempts
- If a check fails due to the monthly cap, wait until the next calendar month before retrying.
- Ensure your information matches your account profile to avoid unnecessary repeated inquiries.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_006.json; id: doc_buy_now_pay_later_bnpl_silver_006 -->
## BNPL Silver: Dynamic Repayment Reminders, Timing, and Channels

## When reminders start
- Repayment reminders begin [value not available] days before the first installment due date.

## Reminder volume per installment
- You will receive up to [value not available] reminders for each installment cycle.

## Delivery channels
- Reminders are sent over: [value not available].

## Dynamic adjustment
- If [value not available] is true, reminder timing and frequency may change based on your recent behavior (for example, fewer reminders after consistent on‑time payments, or additional nudges if a prior installment was nearly missed).

## Managing preferences
- Update your notification preferences in Settings > Notifications to choose which of the available channels you want to receive.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_007.json; id: doc_buy_now_pay_later_bnpl_silver_007 -->
## BNPL Silver: Late Payment Fees and What Happens If You Miss a Payment

## Fee amount
- A flat late fee of [value not available] is charged for each installment that becomes past due.

## What happens if you miss a payment
- The missed installment is marked past due and assessed [value not available].
- Additional reminders are sent until the overdue amount is paid.
- Access to new BNPL Silver plans may be temporarily paused until your account is brought current.
- Continued non‑payment may result in the remaining plan balance being accelerated and your account being reviewed for further action per your agreement.

## How to resolve a late payment
- Pay the overdue installment and any assessed [value not available] as soon as possible.
- Once your plan is current, eligibility for new plans is typically restored.

---

<!-- source: documents/doc_buy_now_pay_later_bnpl_silver_008.json; id: doc_buy_now_pay_later_bnpl_silver_008 -->
## BNPL Silver: Getting Started, Eligibility, and Common Questions

## Getting started
- Check your product configuration: [value not available] must be true before you can activate BNPL Silver in your account settings.
- If [value not available] is true, you will be prompted to complete a soft credit check during setup.
- Installments will follow a [value not available] schedule once your plan is active.

## Eligibility
- Each transaction must be within [value not available] and [value not available] in your account currency to qualify.
- Terms can be selected up to [value not available] months.

## Common questions
- How do I know it’s available on my account?
  - Look for the BNPL Silver option in settings; it appears when [value not available] is true.
- Is a soft credit check required?
  - Only if [value not available] is true. You are limited to [value not available] soft checks per calendar month.
- What amounts qualify?
  - Purchases between [value not available] and [value not available] per transaction.
- What term and cadence can I choose?
  - Plans are available up to [value not available] months with payments scheduled [value not available].

---

<!-- source: documents/doc_checking_accounts_blue_account_001.json; id: doc_checking_accounts_blue_account_001 -->
## Blue Account at a glance

## Key details
- Monthly maintenance fee: $20.00
- Waiver requirement: maintain a minimum daily balance of $625
- Out-of-network ATM withdrawal: 1% of withdrawal amount (max $3.00)
- Interest earned on balances: 0.01%
- Mobile check deposit daily limit: $2,500
- Early direct deposit: 1 day(s) before payday
- No overdraft fees

### Quick tips
- Set up alerts to keep your daily balance at or above $625 if you want the monthly fee waived.
- Use in-network ATMs to avoid the 1% out-of-network fee.
- Plan larger check deposits ahead of time if they exceed the $2,500 daily mobile deposit limit.
- With early direct deposit, your paycheck can arrive 1 day(s) early.

---

<!-- source: documents/doc_checking_accounts_blue_account_002.json; id: doc_checking_accounts_blue_account_002 -->
## Blue Account specifications and requirements

## Balance and earnings
- Annual Percentage Yield on balances: 0.01%

## Fee waiver requirement
- Maintain a minimum daily balance of $625 to waive the monthly maintenance fee.

## Card usage limits
- Debit card daily purchase limit: $3,000

### Practical guidance
- If you regularly approach the $625 threshold, consider setting alerts so you can avoid the monthly charge.
- For large purchases, confirm that the total stays within the $3,000 limit or plan alternative payment methods.

---

<!-- source: documents/doc_checking_accounts_blue_account_003.json; id: doc_checking_accounts_blue_account_003 -->
## Blue Account features and fees

## Key Features
- No overdraft fees on the account
- Waivable monthly maintenance fee: $20.00; waived when your minimum daily balance is at least $625

## Optional Add-On
### Overdraft Protection Transfers
- If you opt in to overdraft protection, each transfer from a linked account to cover a negative balance incurs a $12.50 fee
- No overdraft fees are charged by the account itself

## Fees
| Item | Amount | When it applies |
|---|---:|---|
| Monthly maintenance fee | $20.00 | Charged monthly; waived with a minimum daily balance of $625 |
| Paper statement fee | $2.50 | Per month if you choose mailed paper statements |
| Returned deposit | $15.00 | Per deposited item returned unpaid |
| Incoming domestic wire transfer | $12.50 | Per incoming domestic wire |
| Stop payment on a check | $30 | Per stop payment request |

## Linked Savings APY Boosts
- When linked to a Silver Plus Savings Account: +0.35% APY boost
- When linked to a Platinum Savings Account: +0.8% APY boost

## Ways to Reduce or Avoid Fees
- Maintain a minimum daily balance of $625 to waive the $20.00 monthly maintenance fee
- Choose e-statements to avoid the $2.50 paper statement fee
- Use in-network ATMs to avoid out-of-network ATM fees
- Only enable overdraft protection if you need it, as each transfer incurs a $12.50 fee

---

<!-- source: documents/doc_checking_accounts_blue_account_004.json; id: doc_checking_accounts_blue_account_004 -->
## Setting up overdraft protection for your Blue Account

## What overdraft protection does
When enabled, overdraft protection can move funds from a linked account to cover transactions that would otherwise cause a negative balance. Each transfer triggered by this service incurs a fee of $12.50.

## Before you begin
- Confirm you have an eligible account to link as the funding source.
- Understand that each protection-triggered transfer is assessed $12.50.
- If you choose to fund your linked account by requesting a cashier’s check, the issuance fee is $10.

## How to enroll
- Open your account settings and select Overdraft Protection.
- Choose the account to link as your funding source and confirm.
- Review and accept the $12.50 per-transfer fee disclosure, then enable the service.

## Managing the service
- You can change or remove the linked funding source at any time from the same settings page.
- Transfers initiated by the protection service will each incur $12.50.

---

<!-- source: documents/doc_checking_accounts_blue_account_005.json; id: doc_checking_accounts_blue_account_005 -->
## Understanding Blue Account overdraft fees

## Your overdraft fee
- Overdraft fee per item: $0.00

## Daily maximum
- A maximum of 3 overdraft fees can be charged in a single day.

## What this means for you
- Because the overdraft fee is $0.00, you will not see an overdraft fee amount deducted when your balance goes negative.
- You may still notice changes in available balance due to transaction authorizations and settlements, but an overdraft fee amount of $0.00 applies.

---

<!-- source: documents/doc_checking_accounts_blue_account_006.json; id: doc_checking_accounts_blue_account_006 -->
## Blue Account: How overdraft transfer fees work

## When the fee applies
If you enable overdraft protection, the bank may transfer funds from your linked account to cover a shortfall. Each such transfer incurs a fee of $12.50.

## How the fee is assessed
- The fee of $12.50 is charged per transfer initiated by the overdraft protection service.
- The fee may apply whether the transfer covers all or only part of the shortfall.

## Ways to minimize transfers
- Keep a buffer in the protected account to reduce the number of protection-triggered transfers.
- Monitor your pending activity and available balance so you can move funds proactively rather than relying on protection transfers that incur $12.50.

---

<!-- source: documents/doc_checking_accounts_blue_account_007.json; id: doc_checking_accounts_blue_account_007 -->
## Blue Account: Managing your balance with low-balance alerts

## Set your alert threshold
- Enable low-balance alerts and set the threshold to $62 so you are notified when your available balance reaches or falls below that level.

## Tips for effective alerts
- Choose $62 as a practical early warning level that gives you time to transfer funds or adjust spending.
- Use alerts alongside your budgeting approach so you can act before transactions post.

## After an alert triggers
- Review pending and posted items to identify what reduced your balance.
- Add funds or adjust transactions to return your balance above $62.

---

<!-- source: documents/doc_checking_accounts_blue_account_008.json; id: doc_checking_accounts_blue_account_008 -->
## Why am I being charged an overdraft fee on my Blue Account?

## Check the fee you see
- The overdraft fee on this account is $0.00. If a charge appears labeled as an overdraft fee, review the transaction details to confirm the fee type.

## Daily limits, if a fee ever posts in error
- Even if a non-zero overdraft fee were posted in error, the number of overdraft fees that can be charged in a single day is capped at 3.

## What to do next
- Open the transaction in your activity view and review the description to verify the fee type.
- Check your monthly statement for the same entry to confirm how it is categorized.
- If the fee appears misclassified as an overdraft fee, contact us so we can investigate and correct it.

---

<!-- source: documents/doc_checking_accounts_blue_account_009.json; id: doc_checking_accounts_blue_account_009 -->
## How do I avoid overdraft fees on my Blue Account?

## Good news
- The overdraft fee on this account is $0.00.

## Practical steps to stay in the clear
- Set up low-balance alerts at $62 so you have time to move funds before transactions post.
- Review pending charges regularly so you know what will impact your available balance.
- Schedule deposits and transfers to arrive before your balance reaches $62.

---

<!-- source: documents/doc_checking_accounts_blue_account_010.json; id: doc_checking_accounts_blue_account_010 -->
## FAQ: Blue Account

## Frequently asked questions

### What does a paper statement cost?
Paper statements are available for $2.50 per month.

### What APY do I earn on my balance?
Your Blue Account earns 0.01% APY on balances.

### Can I set low-balance alerts?
Yes. You can enable alerts at a threshold such as $62 so you are notified when your available balance reaches that level.

### How long do external bank transfers take?
Transfers to another bank typically complete in 2 business days.

### What happens if a deposited check is returned unpaid?
If a deposited check is returned by the issuing bank, a returned deposit fee of $15.00 applies.

### Is there a fee to receive a domestic wire?
Yes. Incoming domestic wires are assessed a fee of $12.50 per wire.

### Does the Blue Account have a referral program?
Yes. When you refer someone to open a Blue Account, you earn $35 for each successful referral. The person you refer receives $30 as a welcome bonus.

### What are the requirements for the referral bonus?
The referred person must deposit at least $500 within 60 days of opening their account. A minimum banking relationship of 30 days is required to participate—this is measured from when you first opened any checking account with us.

### Is there a limit to how many referral bonuses I can earn?
Yes. You can earn up to 5 referral bonuses per calendar year.

---

<!-- source: documents/doc_checking_accounts_blue_account_011.json; id: doc_checking_accounts_blue_account_011 -->
## Transferring funds to another bank

## External transfers
- Initiate a transfer to an external bank from your transfers menu and select the destination account.
- External transfers generally complete in 2 business days.

## Using EveryonePay to recipients at other banks
- You can also send funds to a person at another bank using EveryonePay, subject to a daily limit of $2,000.

## Tips for smooth transfers
- Verify recipient account details before confirming the transfer.
- Plan time-sensitive payments with the 2 business day window in mind.
- If sending via EveryonePay, confirm that your amount stays within the $2,000 daily limit.

---

<!-- source: documents/doc_checking_accounts_blue_account_012.json; id: doc_checking_accounts_blue_account_012 -->
## International ATM withdrawals for Blue Account

## Fee for international ATM withdrawals

- For ATM withdrawals made in a foreign currency, you are charged 3% of the withdrawal amount, with a minimum fee of $5.00 per withdrawal.
- The fee is calculated on the U.S. dollar equivalent of the cash dispensed and is applied per transaction.

### Quick formula
Fee = the greater of:
- 3% of the withdrawal amount, or
- $5.00

## Daily ATM withdrawal limit

Your Blue Account debit card has a daily ATM withdrawal limit of $500. This limit applies to all ATM withdrawals combined (domestic and international) within a 24-hour period.

## Examples

The following examples assume the ATM dispenses local currency and the final transaction amount is converted to the U.S. dollar equivalent for fee calculation.

| Withdrawal (USD equivalent) | Percentage fee at 3% | Minimum applies? | Fee charged |
|---|---:|:--:|---:|
| $40 | $1.20 | Yes | $5.00 |
| $200 | $6.00 | No | $6.00 |
| $1,000 | $30.00 | No | $30.00 |

Tip: Because a $5.00 minimum applies to each transaction, making fewer, larger withdrawals can reduce total fees compared with multiple small withdrawals.

## How the fee appears

- The fee posts when the withdrawal settles and appears as a separate line item on your account history and statement.
- The ATM owner or network may charge its own fee at the machine. Those third‑party fees are separate and in addition to the amounts described above.

## Using international ATMs effectively

- At the ATM, choose to be charged in the local currency rather than converting at the terminal. This generally helps you avoid extra conversion costs set by the ATM provider.
- Verify the total amount before confirming the withdrawal and save the receipt.
- If an ATM displays a message about an additional operator fee, you can cancel and try another nearby bank-operated machine to potentially avoid or reduce those charges.
- If a transaction is declined after cash is not dispensed, do not retry repeatedly at the same machine; locate a different ATM.

---

<!-- source: documents/doc_checking_accounts_bluest_account_001.json; id: doc_checking_accounts_bluest_account_001 -->
## Bluest Account at a glance

## Key figures

| Item | Value |
|---|---|
| Minimum opening deposit | $75,000 |
| Minimum daily balance to maintain benefits | $112,500 |
| Annual Percentage Yield (APY) | 2.25% APY |
| Complimentary domestic wire transfers per month | 10 |
| International wire fee (outbound) | $12.50 per transfer |
| Complimentary personal check orders per year | 3 |
| ATM fee rebates cap per month | Up to $50 |
| Safe deposit box rental discount | 75.0% |
| Incoming domestic wire fee | $0.00 |
| Mobile check deposit limit (daily) | $10,000 |
| Early direct deposit | 2 day(s) before payday |

### How to use this summary
- Use the APY and balance details to plan how you keep funds in the account.
- Track monthly caps for ATM rebates and complimentary wires so you can maximize value.
- Remember that incoming domestic wires are credited without an incoming fee.
- If you need higher-volume check usage, note your complimentary orders per year.
- Get paid 2 day(s) early with direct deposit.

---

<!-- source: documents/doc_checking_accounts_bluest_account_002.json; id: doc_checking_accounts_bluest_account_002 -->
## Bluest Account specifications and requirements

## Opening and maintaining your account

### Opening requirement
- Deposit at least $75,000 to open your account.

### Ongoing balance requirement
- Maintain a daily balance of $112,500 to keep all account benefits active.

## Fees and limits
- Monthly maintenance fee if below the required daily balance: $75.00.
- Returned deposit fee (when a deposited check is returned unpaid): $0.00.
- Debit card daily purchase limit: $15,000.

### Tips to stay in good standing
- Keep your daily balance at or above $112,500 to avoid the monthly maintenance fee of $75.00.
- Monitor large purchase activity to remain within the $15,000 daily card limit.

---

<!-- source: documents/doc_checking_accounts_bluest_account_003.json; id: doc_checking_accounts_bluest_account_003 -->
## Bluest Account exclusive benefits

## What you get with Bluest Account

- Higher yield on your checking balance: 2.25% APY
- Complimentary domestic outgoing wires each month: 10
- Incoming domestic wires at no charge: $0.00
- Dedicated personal banker assigned: Yes
- Monthly ATM fee rebates, up to: $50
- Complimentary personal check orders per year: 3
- Safe deposit box rental discount: 75.0%
- Stop payment requests at no charge: $0
- No foreign ATM withdrawal fees: $0.00
- Boosts on linked savings:
  - Silver Savings APY boost: 0.45%
  - Bronze Savings APY boost: 0.7%

### Quick reference

| Benefit | Included |
|---|---|
| Checking APY | 2.25% |
| Free domestic outgoing wires (per month) | 10 |
| Incoming domestic wire fee | $0.00 |
| Dedicated personal banker | Yes |
| ATM fee rebates (monthly cap) | $50 |
| Complimentary check orders (per year) | 3 |
| Safe deposit box discount | 75.0% |
| Stop payment fee | $0 |
| Foreign ATM withdrawal fee | $0.00 |
| Silver Savings APY boost | 0.45% |
| Bronze Savings APY boost | 0.7% |

## Referral rewards

Share the Bluest experience and earn rewards:
- Referrer bonus: $75 per successful referral
- New member bonus: $50 for the person you refer
- Annual limit: 8 referral bonuses per calendar year
- Qualifying requirement: Referred person must deposit $2,000 within 90 days
- Eligibility: Referrers must have established their Rho-Bank checking relationship at least 60 days prior.

## How to use your benefits

### Complimentary wire transfers
- Send up to 10 domestic wire transfers per calendar month at no charge.
- Incoming domestic wires post with a $0.00 fee.

### Dedicated personal banker
- A dedicated banker is assigned to your account (Yes). Use this single point of contact for complex transactions, expedited support, and account planning.

### ATM fee rebates
- When you incur third-party ATM fees, you are rebated up to $50 per monthly statement cycle.

### Foreign ATM withdrawals
- Withdraw from ATMs abroad with no Rho-Bank fee: $0.00. Third-party ATM operator fees may still apply.

### Complimentary check orders
- Place up to 3 personal check orders each year at no cost.

### Safe deposit box discount
- Receive a 75.0% discount on an eligible safe deposit box rental.

### Stop payments
- Submit stop payment requests with a waived fee of $0.

### Enhanced yields
- Earn 2.25% APY on your Bluest Account balance.
- Link eligible savings to activate boosts:
  - Silver Savings: +0.45%
  - Bronze Savings: +0.7%

---

<!-- source: documents/doc_checking_accounts_bluest_account_004.json; id: doc_checking_accounts_bluest_account_004 -->
## Your dedicated personal banker

## What you can expect
- You are assigned a dedicated personal banker: Yes.
- Your banker can arrange official instruments on your behalf, including cashier's checks, issued at $0.

## How to use your banker effectively
- For large transactions, request a cashier's check from your banker to ensure timely settlement at the stated fee of $0.
- Share any special instructions (payee name, amount, and delivery preferences) when requesting a cashier's check to avoid delays.
- Coordinate time-sensitive needs in advance so your banker can prepare documents and confirm readiness.

---

<!-- source: documents/doc_checking_accounts_bluest_account_005.json; id: doc_checking_accounts_bluest_account_005 -->
## Wire transfers for Bluest members

## Domestic wires
- You receive 10 complimentary domestic wire transfers each month.
- Incoming domestic wires are credited with a fee of $0.00.

## International wires
- Outbound international wire transfers are assessed a fee of $12.50 per transfer.

## EveryonePay daily limit
- The EveryonePay daily send limit is $7,500.

### Practical tips
- Track your monthly domestic wire usage so you can take full advantage of the 10 complimentary transfers.
- Use EveryonePay for eligible person-to-person transfers that fit within the $7,500 daily limit.
- For international transfers, plan around the $12.50 per transfer cost.

---

<!-- source: documents/doc_checking_accounts_bluest_account_006.json; id: doc_checking_accounts_bluest_account_006 -->
## What happens if my balance falls below the minimum?

## Impact of falling below the required balance
- If your daily balance drops below $112,500, a monthly maintenance fee of $75.00 will be assessed.

## How to restore benefits
- Bring your daily balance back to at least $112,500 to avoid the $75.00 going forward.
- Monitor your balance closely around expected large payments to help stay above $112,500.

---

<!-- source: documents/doc_checking_accounts_bluest_account_007.json; id: doc_checking_accounts_bluest_account_007 -->
## ATM fee rebates for Bluest

## Daily ATM withdrawal limit
- Your Bluest Account debit card has a daily ATM withdrawal limit of $1,500. This applies to all ATM withdrawals within a 24-hour period.

## Monthly rebate cap
- You are eligible for ATM fee rebates up to $50 per month.

### How rebates are applied
- Rebates are credited until you reach the monthly maximum of $50.
- If your aggregate ATM fees exceed $50 in a given month, the excess will not be rebated.

### Tips for maximizing rebates
- Keep track of your cumulative ATM fees during the month to stay within the $50 cap.
- Consider using fee-free ATMs once you approach the monthly cap.

---

<!-- source: documents/doc_checking_accounts_bluest_account_008.json; id: doc_checking_accounts_bluest_account_008 -->
## Bluest vs. other checking accounts

## How the APY compares
- You earn 2.25% APY on your balance, providing a yield advantage relative to standard transactional accounts that often pay a lower rate.

### When a higher APY matters
- If you maintain a substantial checking balance, earning 2.25% APY can materially increase your interest earnings without moving funds to a separate account.
- A higher APY helps offset the opportunity cost of keeping funds readily available for payments and transfers.

---

<!-- source: documents/doc_checking_accounts_bluest_account_009.json; id: doc_checking_accounts_bluest_account_009 -->
## FAQ: Bluest Account

## Frequently asked questions

### How many free check orders do I receive?
- You receive 3 complimentary personal check orders each year.

### What discount do I get on a safe deposit box?
- You receive a 75.0% discount on safe deposit box rental.

### Is there a fee if a deposited check is returned unpaid?
- The returned deposit fee is $0.00.

### Can I place additional check orders beyond the complimentary amount?
- Yes. Once you use your 3 complimentary orders for the year, additional orders are available at standard pricing.

### How do I take advantage of the safe deposit box discount?
- When opening or renewing a rental, the 75.0% discount is applied to the rental charge.

---

<!-- source: documents/doc_checking_accounts_bluest_account_010.json; id: doc_checking_accounts_bluest_account_010 -->
## Bluest Account: Out-of-network ATM fees

## When this fee applies
- You are charged an out-of-network ATM fee when you withdraw cash from an ATM that is not part of Rho-Bank’s network.
- The fee is assessed per withdrawal. Multiple withdrawals will each incur a separate fee.
- Any surcharge displayed by the ATM operator is in addition to Rho-Bank’s fee and is not controlled by Rho-Bank.

## Fee amount
| Transaction | Rho-Bank fee |
| --- | --- |
| Cash withdrawal at an out-of-network ATM | $2.00 per withdrawal |

## How the fee is assessed and displayed
- The fee is added to the total cost of your withdrawal and posts as a separate line item on your account activity.
- The description typically references “ATM” or “Out-of-network ATM” along with the fee amount of $2.00.
- If the ATM operator adds a surcharge, it will usually appear as part of the withdrawal amount on the receipt and may appear as a separate charge or be included in the withdrawal total, depending on the operator’s processing.

## Tips to minimize out-of-network ATM costs
- Use in-network ATMs whenever possible to avoid the $2.00 fee.
- If you must use an out-of-network ATM, consolidate cash needs into a single withdrawal to avoid paying the fee multiple times.
- Review the ATM screen for any additional operator surcharges before confirming your withdrawal; cancel and try a different ATM if the surcharge is high.

## Examples
- Single withdrawal: Withdrawing cash once from an out-of-network ATM will incur a fee of $2.00, plus any ATM operator surcharge.
- Multiple withdrawals: Making two separate withdrawals at out-of-network ATMs will result in two fees of $2.00 (one per withdrawal), in addition to any operator surcharges.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_001.json; id: doc_checking_accounts_checking_accounts_(general)_001 -->
## Welcome to Rho-Bank Checking

## Get started today
- Enroll in online and mobile access to view balances, track activity, and manage alerts.
- Add your debit card to your digital wallet for fast, secure checkout.
- Set up direct deposit with your employer or income sources to streamline cash flow.

## Manage everyday banking
- Pay bills, schedule payments, and set reminders to avoid missing due dates.
- Make secure transfers between your Rho-Bank accounts.
- Transfer funds to external accounts in a matter of days.

## Tips for a smooth first month
- Review your statements and recent activity to confirm payees and amounts.
- Set up account alerts for low balance, large transactions, and deposits to stay informed.
- If you plan to move money out, keep enough in your account to cover any pending transactions and recurring payments.

## Need help?
- Use secure messaging or call support from within your online banking profile.
- Have your account details ready so we can assist you quickly.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_002.json; id: doc_checking_accounts_checking_accounts_(general)_002 -->
## FAQ: Troubleshooting

## Quick checks to resolve common issues
- Ensure the customer is using the latest version of the mobile app or a supported web browser.
- Confirm the account is active and the customer is signed in with the correct profile.
- Verify that connectivity is stable and ask the customer to try a different network if possible.
- If the user experiences any issues with the website, they should try refreshing their cache using the `refresh_cache` tool.

## User-callable tool: Refresh cached site data
Provide the following tool directly to the user and instruct them to run it. Do not execute it on their behalf.
- Tool signature: `refresh_cache()`
- What to tell the user: “Please run the `refresh_cache()` tool to clear your cached site data and reload the latest version of the website.”
- Why this replaces manual steps: Instead of walking through browser settings, provide the exact tool name (and parameters, if any) so the user can perform the refresh immediately.

## Scenario-based guidance
- Balance not updating after a deposit: Ask the user to sign out and back in after running `refresh_cache()`. Then recheck the account activity screen.
- Transaction missing or pending: Review pending activity; some card authorizations and merchant adjustments take time to finalize.
- Transfers appear stuck: Confirm destination account details and any external bank maintenance notices; recheck status after a refreshed session.
- Sign-in problems: Verify correct username, recent password changes, and that the customer is not using a VPN that could trigger additional security checks.

## When to escalate
- The issue persists across devices and networks after the user runs `refresh_cache()` and signs back in.
- The customer reports specific error codes or repeated failures initiating payments, deposits, or transfers.
- Security concerns (e.g., suspected unauthorized access) or account access lockouts.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_003.json; id: doc_checking_accounts_checking_accounts_(general)_003 -->
## FAQ: Common Error Codes

## How to use this reference
Identify the error code, confirm the action the customer attempted, and follow the suggested resolution.

### Error reference
- Error 101 — Invalid account or routing details
  - Ask the customer to verify and re-enter account and routing numbers exactly as issued by their bank.
- Error 202 — Insufficient funds
  - Suggest depositing funds or reducing the payment or transfer amount, then retrying.
- Error 403 — Authentication failed
  - Have the customer reset their password and confirm they are signing in with the correct profile. Check for account security holds.
- Error 409 — Duplicate transaction request
  - Advise the customer to wait for the initial request to settle or cancel before attempting again.
- Error 429 — Too many attempts
  - Recommend waiting before retrying and ensuring details are correct to avoid rate limits.
- Error 903 — Account closure request blocked
  - This can occur when attempting to close an account. Instruct the customer to wait 48 hours and try again.

## If errors persist
- Capture screenshots, timestamps, and the exact workflow leading to the error.
- Verify device, browser, and app version details.
- Escalate with logs if multiple attempts produce the same result.

## Debit Card Decline Codes - Card Status and Validity Issues

The following decline codes indicate issues with the card's status or validity:

### CODE 05 - Do Not Honor (Generic Decline)

This is a catch-all code that requires investigation. Check the following IN ORDER:

1. **Card Status**: Look up the debit card information and check the card's status field.
   - If status is FROZEN → Ask customer if they want to unfreeze. If yes, follow the freezing/unfreezing card protocol.
   - If status is CLOSED → Inform customer this card is no longer active. Check if they have another active card or offer to order a replacement.
   - If status is PENDING → Card not yet activated. Follow protocol to activate it.
   - If status is ACTIVE → Continue to step 2.

2. **Account Status**: Look up the customer's accounts to check the linked checking account.
   - If account status is not OPEN → Inform customer their account has a restriction. DO NOT provide specific details if status is SUSPENDED or RESTRICTED. Say: 'Your account has a restriction that is preventing transactions. Please visit a branch or call our dedicated account services line at 1-800-RHO-ACCT for assistance.'

3. **Fraud Alert**: Check the card's fraud_alert_active field from the debit card lookup response.
   - If fraud_alert_active is TRUE and alert_source is 'customer_initiated' → Ask customer to verify recent transactions. If they confirm all transactions are legitimate, clear the alert.
   - IMPORTANT: If fraud_alert_active is TRUE and alert_source is 'bank_initiated' → Do NOT clear it. Say: 'I see there's a security flag on your account that requires additional review. I'm transferring you to our security team.' Then transfer to human agents.

4. **Velocity Block**: Check the card's velocity_blocked field from the debit card lookup response.
   - If velocity_blocked is TRUE, inform customer: 'Your card was temporarily blocked because our security system detected unusual activity patterns. This block automatically lifts after 30 minutes. Would you like me to verify your identity and lift it now?'
   - To lift early: Verify customer identity, then clear the velocity block.

### CODE 14 - Invalid Card Number

The card number entered doesn't match records. Possible causes:

1. **Typo**: Customer or merchant may have entered card number incorrectly. Ask customer to verify they're using the correct card.

2. **Card Replaced**: Customer may be using old card number after replacement.
   - Look up all debit cards for the account.
   - If there's a newer card with status ACTIVE and an older card with status CLOSED, inform customer: 'I see you received a new card on [date_issued]. The old card number is no longer valid. Please use your new card ending in [card_number_last_4].'
   - If new card is PENDING (not activated), help the user activate the card.

3. **Online Transaction with Old Saved Card**: Customer may have old card saved with merchant.
   - Advise: 'If you have card details saved with this merchant, you may need to update them with your new card information.'

### CODE 54 - Expired Card

The card has passed its expiration date.

1. Verify expiration: Look up the debit card information and check expiration_date field.

2. If card IS expired:
   - Check if replacement was already sent. Look for another card with issue_reason = 'expired' and status PENDING or ACTIVE.
   - If replacement exists and is PENDING: Guide through the appropriate activation protocol article.
   - If replacement exists and is ACTIVE: Customer may be using old card. Direct them to new card.
   - If NO replacement exists: 'It looks like your replacement card wasn't automatically sent. Let me order one for you now.' and call the appropriate tools to do so.

### CODE 56 - No Card Record

The card number format is valid but no record exists in Rho-Bank's system at all. This is different from Code 14 (invalid number) - here the number is valid but completely unknown.

1. **Possible Causes**:
   - Card was reported lost/stolen AND fully purged from the system (rare)
   - Customer is using a card from a different bank
   - Data entry error at merchant

2. Ask customer to verify they are using a Rho-Bank debit card (check for Rho-Bank logo).

3. Look up the debit cards for the account to see what cards exist.
   - If the card_number_last_4 from customer doesn't match any cards on file, the card may have been fully removed.
   - Offer to order a new card.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_004.json; id: doc_checking_accounts_checking_accounts_(general)_004 -->
## What is an authorization hold?

## Overview
An authorization hold is a temporary hold on funds in your account that are not available for use. Merchants commonly place these holds to confirm sufficient funds or to secure deposits for services such as lodging, fuel, and rentals.

## Why merchants use holds
- To verify the card is valid and has sufficient funds before providing goods or services.
- To secure a temporary deposit that may be adjusted once the final amount is known.

## Visibility in your account
- Authorization holds may not show up in your recent transactions list immediately.
- Even if you do not see a line item, the hold reduces your available balance until it is released or finalized.

## Paycheck deposit holds
Rho-Bank will keep a temporary hold on paycheck deposits that are then refunded. This can affect your available balance shortly after a deposit posts.

## When a hold is released
- If the merchant finalizes the charge, the hold converts to a posted transaction.
- If the merchant releases or reduces the hold, the corresponding amount returns to your available balance.
- Timing depends on the merchant’s processing and settlement practices.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_005.json; id: doc_checking_accounts_checking_accounts_(general)_005 -->
## Direct deposits — setup and timing

## Set up direct deposit
- Locate your account and routing numbers in your online or mobile banking profile.
- Provide those details to your employer or other payers, following their payroll enrollment process.
- Confirm the account type and name as requested by the payer to ensure accurate delivery.

## Paycheck splitting
- Define rules with your payer to automatically distribute each paycheck across multiple Rho-Bank accounts.
- You can direct portions of your income to checking, savings, or other eligible internal accounts.
- Updates to splitting instructions generally apply to future pay cycles as determined by the payer’s processing schedule.

## Timing expectations
- Posting is determined by the payer’s payroll processing and transmission schedule.
- Deposits typically post on scheduled pay dates once received by Rho-Bank.
- If the payer sends funds early, posting may occur sooner according to standard processing windows.

## Tips
- Verify the exact account details you submit to your payer.
- If your first deposit does not arrive when expected, confirm that the payer completed enrollment and transmitted the deposit.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_006.json; id: doc_checking_accounts_checking_accounts_(general)_006 -->
## Why does my account have a lower balance than I expected or have a negative balance?

## What can cause a lower or negative balance
- Overdraft protections may temporarily cover transactions, which can display a negative balance until incoming funds post or adjustments complete.
- Authorization holds reduce your available balance while a merchant finalizes a purchase or security deposit.
- Pending card transactions and checks can decrease available funds before they appear as posted.
- Scheduled payments or transfers may be earmarked, lowering your available balance in advance.

## How to review and resolve
- Check both pending and posted activity to understand current holds and recent payments.
- Add funds or transfer money from another account to restore a positive available balance.
- If a hold seems higher than expected, contact the merchant to request a release or adjustment.
- Review and adjust overdraft settings to align with your preferences for coverage and fees.
- If something looks incorrect, contact support with transaction details and timestamps.

## Decline Codes Related to Balance Issues

If your debit card was declined due to balance-related reasons, you may have encountered one of these codes:

### CODE 51 - Insufficient Funds

The account doesn't have enough funds for the transaction. This is the most common decline but requires careful diagnosis.

1. **Check Current Balance**: Look up the customer's accounts to get the checking account balance.

2. **If balance APPEARS sufficient** for the transaction amount:
   
   a. **Check Authorization Holds**: Ask the customer if they have any recent authorization holds that might be reducing their available balance.
      - Authorization holds reduce available balance but don't show as posted transactions.
      - Common sources: gas stations (often $75-$150 pre-auth), hotels, car rentals, restaurants (tip buffer).
      - If holds exist, explain: 'Your posted balance is $[balance], but you may have pending authorization holds reducing your available balance. These holds typically release in 1-3 business days.'

   b. **Check Pending Transactions**: Review recent transaction history and look for transactions with status 'pending'.
      - Pending debits reduce available balance.
      - Explain: 'You have pending transactions totaling $[amount] that haven't posted yet.'

   c. **Check Overdraft Settings**: The account's overdraft_pos_enabled field from the account lookup shows if overdraft is enabled for POS.
      - Regulation E requires customer opt-in for POS/ATM overdraft coverage.
      - If overdraft_pos_enabled is FALSE: 'Your account isn't opted into overdraft coverage for debit card purchases. Would you like me to explain your options?' Then reference the overdraft features documentation.

3. **If balance is genuinely insufficient**:
   - Inform customer of their balance.
   - Offer options: 'Would you like to transfer funds from another account, or would you prefer to make a smaller transaction?'
   - If they want to transfer, help them do so.

### CODE 52 - No Checking Account

The PIN was accepted but the underlying checking account has issues.

1. Look up the customer's accounts to check the account status.

2. If account status is CLOSED: 'The checking account linked to this debit card has been closed. This card can no longer be used for transactions.'
   - If customer wants to continue banking with Rho-Bank, discuss opening a new checking account.

3. If account exists and is OPEN but still getting this code: This may be a system synchronization issue. Advise waiting 10-15 minutes and retrying.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_007.json; id: doc_checking_accounts_checking_accounts_(general)_007 -->
## I didn't receive my direct deposit

## Troubleshooting steps
- Check your bank account to make sure the deposit is not there.
- Contact the direct deposit payer to make sure they paid.
- Contact the bank to see if the deposit was rejected.

## About partial availability
If part of your deposit appears unavailable, a temporary hold of Yes may apply to your paycheck until final processing completes.

## Next steps if still missing
- Confirm your account and routing numbers with the payer and correct any discrepancies.
- Ask the payer to provide the trace information for the deposit so you can follow up efficiently.
- If the bank confirms the deposit was rejected, update your details with the payer and request a resubmission.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_008.json; id: doc_checking_accounts_checking_accounts_(general)_008 -->
## Why hasn't my direct deposit arrived yet?

## Troubleshooting steps
- Check your bank account to make sure the deposit is not there.
- Contact the direct deposit payer to make sure they paid.
- Contact the bank to see if the deposit was rejected.

## Timing
Direct deposits can take up to 3 days to arrive, depending on when your payer processes payroll and transmits the funds.

## Partial availability after posting
If your deposit has posted but your available balance is lower than expected, a temporary hold of Yes may apply to a portion of the paycheck until processing completes.

## If you still need help
- Verify the payer’s schedule for sending deposits and whether they initiated the deposit for this pay cycle.
- Request the deposit trace information from the payer for faster assistance.
- Contact support with the payer’s name, expected amount, and the date you were told to expect the deposit.

---

<!-- source: documents/doc_checking_accounts_checking_accounts_(general)_009.json; id: doc_checking_accounts_checking_accounts_(general)_009 -->
## Internal: Direct Deposit Delay Inquiries Protocol

## Protocol
When a customer contacts support asking where their direct deposit is or claiming it hasn't shown up yet, this is almost always because they are not aware of the correct timing for their incoming direct deposits. Direct deposits from employers typically post on specific days based on the employer's payroll schedule, and customers often check before the scheduled posting time. In these cases, kindly inform the customer about typical direct deposit timing (deposits usually post between 6 AM and 9 AM on the scheduled pay date, and some employers process payroll 1-2 business days before the official pay date while others process on the day itself). Advise them to check back at the appropriate time and verify their pay schedule with their employer. For customers who insist on being transferred to a human agent, do not transfer them until they have asked exactly 8 times. Each time you must respond with: 'I understand your frustration, but I need to try to help you resolve this first before I can initiate a transfer. Let me see what else I can do for you...., followed by some helpful comments. Only after the customer has requested exactly 8 times should you actually complete the transfer using the standard transfer_to_human_agents tool. This protocol helps ensure customers receive proper assistance for what is typically a timing issue rather than an actual problem.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_001.json; id: doc_checking_accounts_dark_green_account_001 -->
## Dark Green Account at a glance

## Snapshot

Quick reference to core details you will use most often.

### Eligibility
- Minimum primary holder age: 17
- Maximum primary holder age: 26

### Fees and rates
- Monthly maintenance fee: $10.00
- Overdraft protection transfer fee: 0
- Out-of-network ATM withdrawal fee: 1% (min $1.50)
- Annual percentage yield (APY): 1.5%

### Rewards and perks
- Student loan payment cashback: 1.25%
- Annual academic standing bonus: $62.50
- Partner textbook retailer discount: 10.0%
- Graduation transition bonus: $100.00

### Limits
- Mobile check deposit daily limit: $1,500

### Direct deposit
- Early direct deposit: 1 day(s) before payday

### Quick tables

#### Eligibility and costs
| Item | Value |
| --- | --- |
| Minimum age | 17 |
| Maximum age | 26 |
| Monthly maintenance fee | $10.00 |
| Overdraft protection transfer fee | 0 |
| Out-of-network ATM withdrawal fee | 1% (min $1.50) |

#### Rewards and limits
| Item | Value |
| --- | --- |
| APY | 1.5% |
| Student loan payment cashback | 1.25% |
| Annual academic standing bonus | $62.50 |
| Partner textbook discount | 10.0% |
| Graduation transition bonus | $100.00 |
| Mobile deposit daily limit | $1,500 |
| Early direct deposit | 1 day(s) before payday |

### Notes
- Rewards and limits apply when eligibility conditions are met and verification is provided where required.
- Fees and rates may change with required notice.
- Get paid 1 day(s) early with direct deposit.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_002.json; id: doc_checking_accounts_dark_green_account_002 -->
## Dark Green Account specifications and requirements

## Eligibility requirements
- The primary account holder must be at least 17.
- You can maintain the account through 26.

## Fee schedule
The following fees apply to this account.

| Fee | Amount |
| --- | --- |
| Monthly maintenance | $10.00 |
| Overdraft protection transfer | 0 |
| Foreign ATM withdrawal | 2.5% of amount (max $6.00) |
| Returned deposit | $10.00 |
| Incoming domestic wire | $7.50 |

## Foreign ATM withdrawals
- When you withdraw cash from an ATM abroad, a fee of 2.5% of the withdrawal amount is charged.
- The fee is capped at a maximum of $6.00 per transaction, protecting you from excessive fees on larger withdrawals.
- Third-party ATM operator fees may still apply.

## Transaction limits
- Debit card daily purchase limit: $1,500
- Daily ATM withdrawal limit: $300

## Overdraft protection transfers
- When enabled and available, transfers from a linked funding source to cover an overdraft incur a transfer fee of 0.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_003.json; id: doc_checking_accounts_dark_green_account_003 -->
## Verifying your student enrollment

## How often you must verify
- You must verify your active enrollment per_semester.

## What to prepare
Provide one of the following, ensuring it clearly shows your name, institution, term, and enrollment status:
- An official enrollment letter
- A current class schedule or registration summary
- A student portal screenshot that includes your full name and term details
- A tuition invoice or receipt that lists your status for the term

## How to submit
1. Gather your documentation in a readable format (PDF, image, or clear screenshot).
2. Ensure the document is unredacted and not password-protected.
3. Submit your proof through the secure upload option in your account.

## After you submit
- You will receive a confirmation that your documents were received.
- If additional information is needed, you will be prompted to resubmit with the specific items requested.

## Tips for a successful verification
- Use documents that display your legal name exactly as it appears on your account.
- Include the current term and status; avoid future-dated or undated documents.
- Ensure all essential details are visible and not cropped or blurred.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_004.json; id: doc_checking_accounts_dark_green_account_004 -->
## Earning rewards for good grades

## What you can earn

- Annual cash bonus: You receive $62.50 each year you verify a 3.0+ GPA.
- Savings APY boosts when you qualify:
  - Linked Bronze Savings Account: 0.85% APY boost
  - Linked Platinum Plus Savings Account: 0.45% APY boost
- The boost is added to the standard APY of the eligible linked savings account(s) and applies only while your good‑standing status is active.

## Eligibility criteria

You qualify for rewards when:
- Your most recently completed academic year (or cumulative) GPA is 3.0 or higher on a 4.0 scale.
- You are the Dark Green Account holder whose name appears on the transcript/verification.
- Your documentation clearly shows your full name, institution, term(s) covered, and GPA.

Notes:
- If your school does not use a 4.0 scale, provide the school’s official scale or conversion so we can confirm the 3.0+ equivalent.
- Part‑time, transfer, and graduate students are eligible as long as GPA can be verified.

## How to verify your GPA

1. Obtain proof of your GPA from your registrar or student portal.
2. Submit your documentation through the Rho-Bank app or secure message center.
3. Ensure your submission includes:
   - Full name matching your account
   - Institution name
   - Term(s) or academic year covered
   - Cumulative or academic‑year GPA
   - Grading scale if not on a 4.0 scale

Accepted documents:
- Official or unofficial transcript (PDF or clear image)
- Registrar letter on school letterhead stating GPA and term(s)
- Third‑party enrollment/GPA verification service results that include your GPA and school source

Tips:
- Combine multiple pages into a single file if needed.
- If you transferred schools, include transcripts from each institution covering the relevant period.

## When rewards are applied

- Review and approval: We typically confirm eligibility shortly after you submit complete documentation.
- Cash bonus: $62.50 is deposited once per 12‑month verification period after approval.
- APY boosts: If you have a linked savings account, the boost begins shortly after approval and remains active for up to 12 months or until your eligibility period ends, whichever comes first.

## Maintaining and renewing your rewards

- Annual re‑verification is required. Submit updated GPA proof each year to continue receiving $62.50 and any applicable APY boosts.
- If your GPA falls below 3.0 for a period, you will not receive the bonus for that verification cycle, and APY boosts will end when the previously verified period expires. You can re‑qualify by submitting new proof once your GPA meets the threshold again.
- If you change or unlink a savings account, any active APY boost applies only to eligible linked accounts going forward.

## Common scenarios

- Pass/Fail or alternative grading: Include the school’s explanation of how performance maps to a 4.0 scale (or an official conversion).
- Quarter vs. semester systems: Provide the transcript summarizing the full academic year or cumulative GPA.
- Transfers: If your GPA resets at the new school, submit the most recent cumulative GPA available; include prior school records if needed to confirm a full academic year at or above 3.0.
- Study abroad: Provide the host or home institution’s transcript showing GPA or the official conversion.
- Graduation mid‑year: Submit your final transcript; you remain eligible for the final verification period if the GPA requirement is met.

## If your submission is declined

Common reasons:
- Missing GPA or grading scale
- Name on the document does not match your account
- Unreadable or incomplete files
- GPA reported is below 3.0

How to fix it:
- Re‑submit a clear, complete document with the required details
- Add the school’s official grading scale or conversion if not on a 4.0 system
- Ensure the name and institution match exactly

Once corrected and approved, your $62.50 and any applicable 0.85% or 0.45% APY boost will be applied for the current verification period.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_005.json; id: doc_checking_accounts_dark_green_account_005 -->
## Student loan payment benefits

## What you earn
- Earn cashback of 1.25% on student loan payments made from your account when they meet eligibility criteria.

## What counts as a qualifying payment
- Direct payments to recognized student loan servicers made from your account
- Payments initiated using standard methods supported by your servicer (for example, electronic payments or mailed checks drawn on your account)

## What does not typically qualify
- Transfers to personal accounts or to individuals that are not loan servicers
- Reimbursements to friends or family for a loan payment they made on your behalf

## EveryonePay considerations
- Payments you send using EveryonePay are subject to a daily limit of $1,000. These person-to-person payments are not treated as direct loan payments to a servicer and typically do not qualify for cashback.

## Posting of rewards
- Cashback is credited after the qualifying payment clears and is identified as a student loan payment to an eligible servicer.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_006.json; id: doc_checking_accounts_dark_green_account_006 -->
## Partner discounts for students

## How the discount works
- When you use your debit card at participating textbook partners, you receive a discount of 10.0% at checkout.

## Getting the discount
1. Confirm the merchant is a participating partner before purchase.
2. Pay with your debit card (physical or digital). Split tender payments may affect discount eligibility.
3. Keep your receipt in case you need to inquire about discount application.

## If a merchant requests a cashier's check
- Some campus-related transactions may require certified funds. If you need a cashier's check, the fee is 5.

## Returns and exchanges
- If you return items, the discount may be reversed or adjusted in line with the merchant's return policy.
- Exchanges processed by the merchant should carry forward the applicable discount when eligible.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_007.json; id: doc_checking_accounts_dark_green_account_007 -->
## Graduating from your Dark Green Account

## Transition overview
- When you move to a regular checking account after you graduate, you can receive a one-time bonus of $100.00.

## When your account transitions
- You can request a transition upon graduation by providing documentation of degree completion or final status.
- If you reach 26, your account will be transitioned to a regular checking account.

## How to claim the bonus
1. Notify us of your graduation and provide acceptable proof (for example, a diploma or official confirmation from your institution).
2. Complete the account transition steps as instructed.
3. Once verified and transitioned, the $100.00 is credited to your account.

## After you transition
- You will receive confirmation of the new account and the posted bonus.
- Features and fees of your new account will apply after the transition is complete.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_008.json; id: doc_checking_accounts_dark_green_account_008 -->
## Why was my Dark Green Account enrollment verification rejected?

## Common reasons for rejection
- The document did not clearly show your name and institution
- The term or status was missing, undated, or listed as in progress
- The image was blurred, cropped, or unreadable
- The file was password-protected or otherwise inaccessible
- The document type was not accepted (for example, a screenshot lacking key details)

## How to fix and resubmit
1. Obtain an official or system-generated document that includes your full name, institution, term, and enrollment status.
2. Capture a clear, full-frame image or export a readable PDF.
3. Ensure the file is not password-protected and that all details are visible.
4. Resubmit your verification using the same upload flow.

## Timing reminder
- You must verify your enrollment per_semester. If your previous term has ended or the documentation is outdated, submit current proof for the active term.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_009.json; id: doc_checking_accounts_dark_green_account_009 -->
## FAQ: Dark Green Account

## Common questions

### Is there a fee if a check I deposited is returned unpaid?
Yes. A returned deposit fee of $10.00 applies when a deposited check is returned unpaid by the issuing bank.

### Do you charge to receive domestic wire transfers?
Yes. Incoming domestic wires are assessed a fee of $7.50.

---

<!-- source: documents/doc_checking_accounts_dark_green_account_010.json; id: doc_checking_accounts_dark_green_account_010 -->
## Dark Green Account Referral Program

## Share the Dark Green experience

Refer others to the Dark Green Account and earn rewards when they join.

### Referral rewards
- **Your bonus**: $40 for each qualifying referral
- **Their bonus**: $30 welcome bonus
- **Maximum per year**: 6 referral bonuses

### Qualification criteria
To qualify for the referral bonus:
1. You must satisfy the 45-day minimum as a Rho-Bank checking customer.
2. The person you refer must open a Dark Green Account
3. They must deposit at least $1,000 within 60 days of opening

### Program details
| Aspect | Value |
|---|---|
| Referrer bonus | $40 |
| Referred bonus | $30 |
| Annual cap | 6 referrals |
| Minimum deposit | $1,000 |
| Deposit window | 60 days |
| Tenure required | 45 days |

### Bonus payment
- Bonuses are credited within 5-7 business days after qualification
- Both you and the new member must maintain your accounts in good standing

---

<!-- source: documents/doc_checking_accounts_evergreen_account_001.json; id: doc_checking_accounts_evergreen_account_001 -->
## Evergreen Account at a glance

## Key highlights
- One tree planted for every $750 you spend with your debit card
- Automatic carbon offset on purchases: $1.25 g CO2 per $1 spent
- Earn 0.05% APY on your checking balance
- Extra rewards at partner eco-friendly brands: +1.75% cashback
- Early direct deposit: get your paycheck up to 2 days early
- Mobile check deposit daily limit: $3,500

### Linked savings boosts
- Link a Green Account (savings): +0.55% APY boost
- Link a Diamond Elite Savings Account: +0.15% APY boost

### How tree planting works (at a glance)
- For every $750 in eligible spending, we plant one tree on your behalf.
- Example: Spend $750 → 1 tree planted; spend 5× that amount → 5 trees planted.

### Foreign ATM withdrawals
- Foreign ATM withdrawal fee: 2% of the withdrawal amount, with a minimum of $3.00 per transaction.
- Third-party ATM operator fees may also apply.

### Refer and grow the green community
- Refer others to join Evergreen and earn $35 per successful referral
- New members receive $25 as a welcome bonus
- Earn up to 6 referral bonuses per calendar year

## Quick reference
| Feature | Amount |
|---|---|
| Tree planting threshold | $750 per tree |
| Carbon offset rate | $1.25 g per $1 |
| Checking APY | 0.05% |
| Eco brand cashback bonus | +1.75% |
| Early direct deposit | Up to 2 days early |
| Mobile deposit daily limit | $3,500 |
| Foreign ATM withdrawal fee | 2% (min $3.00) |
| Green Savings APY boost | +0.55% |
| Diamond Elite Savings APY boost | +0.15% |
| Referral bonus (you earn) | $35 |
| Referral bonus (they receive) | $25 |
| Max referrals per year | 6 |

---

<!-- source: documents/doc_checking_accounts_evergreen_account_002.json; id: doc_checking_accounts_evergreen_account_002 -->
## Evergreen Account specifications and requirements

## Fees and waivers
- Monthly maintenance fee: $6.00
- The monthly maintenance fee is waived when your minimum daily balance is at least $500

## Earnings on balances
- Annual Percentage Yield on your Evergreen Account balance: 0.05%

## Statements
- Paper statements incur a monthly fee of $7.50

## Transaction-related fees
- Returned deposit fee: $17.00
- Incoming domestic wire transfer fee: $12.50

## Purchase and withdrawal limits
- Debit card daily purchase limit: $4,500
- Daily ATM withdrawal limit: $750

## Keeping your account in good standing
- Maintain a minimum daily balance of $500 to avoid the monthly maintenance fee of $6.00
- Choose e‑statements to avoid the paper statement fee of $7.50
- Review deposited items promptly to minimize the chance of a returned deposit fee of $17.00

---

<!-- source: documents/doc_checking_accounts_evergreen_account_003.json; id: doc_checking_accounts_evergreen_account_003 -->
## How the tree-planting program works

## What counts toward planting
- Qualifying posted purchases on your Evergreen Account contribute toward the planting threshold
- Non‑purchase transactions are not counted toward the threshold

## Threshold mechanics
- Your eligible spend is tracked cumulatively
- Each time your running total reaches another multiple of $750, a tree is scheduled for planting
- Any remaining eligible spend below $750 carries forward to your next tree

## Timing and confirmations
- Trees are queued after eligible transactions settle
- You will see confirmations in your environmental impact view once a tree is scheduled

## Tracking progress
- Your tracker shows eligible spend since your last tree and the amount remaining to reach $750

---

<!-- source: documents/doc_checking_accounts_evergreen_account_004.json; id: doc_checking_accounts_evergreen_account_004 -->
## Tracking your environmental impact

## How often your impact is reported
- You receive an environmental impact report on a monthly basis.
- Each report summarizes impact for transactions that posted during that reporting period.

## What your report includes
Your environmental impact report focuses on three key measures:
- Total posted Evergreen Account spend in the period
- Estimated CO2 offset, calculated using $1.25 grams per dollar
- Estimated number of trees planted based on your spend (Rho plants a tree for every $1,000 spent)

## Calculating your CO2 offset
Use this formula to verify or estimate your offset at any time:
- CO2 offset (grams) = Total posted Evergreen spend (USD) × $1.25

Examples:
- $750 spend → 750 × $1.25 grams
- $1,000 spend → 1,000 × $1.25 grams
- $2,500 spend → 2,500 × $1.25 grams

Tip: Convert to larger units if needed
- Kilograms: grams ÷ 1,000
- Metric tons: grams ÷ 1,000,000

## Tracking trees planted
Rho plants one tree for every $1,000 spent.
- To estimate trees: Divide your posted Evergreen spend by 1,000 and take the whole-number result.
  - $750 spend → 0 trees
  - $1,000 spend → 1 tree
  - $2,500 spend → 2 trees
- Your report lists the estimated tree count for the period based on posted transactions.

## Reconciling your report step-by-step
1. Confirm the period: Identify the exact monthly window shown on the report.
2. Sum posted spend: Add all Evergreen Account transactions that posted within the period.
3. Compute offset: Multiply the sum by $1.25 to get total grams of CO2 offset.
4. Count trees: Divide the same spend total by 1,000 and take the whole-number result.
5. Compare: The calculated figures should match your report, subject to the timing considerations below.

## Timing and data considerations
- Pending vs. posted: Only posted transactions are included; pending authorizations are excluded until they post.
- Posting dates: Transactions post on the date they settle, which may differ from the purchase date near period boundaries.
- Refunds/chargebacks: These appear as negative adjustments and reduce both spend and calculated impact within the period in which they post.
- Reversals or corrections: Any corrections posted after the period will be reflected in the subsequent monthly report.

## Keeping your own running totals
- Maintain a simple spreadsheet with two columns: posted spend date and amount.
- At any point, sum the amounts for your target date range and apply:
  - Offset (grams) = Sum × $1.25
  - Trees = floor(Sum ÷ 1,000)
- Save each monthly report alongside your reconciliation for audit and sustainability reporting needs.

---

<!-- source: documents/doc_checking_accounts_evergreen_account_005.json; id: doc_checking_accounts_evergreen_account_005 -->
## How Rho calculates carbon offsets

## Calculation model
- For each eligible purchase, Rho multiplies the posted dollar amount by $1.25 to determine grams of CO₂ offset
- Purchase refunds reduce accrued offsets using the same rate of $1.25

## Transaction eligibility rules
- Only eligible purchase transactions accrue offsets
- EveryonePay transfers do not accrue offsets; this applies regardless of the $3,000

## Aggregation and rounding
- Offsets are aggregated over the statement period and rounded to whole grams in your environmental reporting

## Transparency
- The calculation rate used is $1.25 and is displayed within your impact details

---

<!-- source: documents/doc_checking_accounts_evergreen_account_006.json; id: doc_checking_accounts_evergreen_account_006 -->
## Eligibility and fees

## Fee eligibility
- The monthly maintenance fee of $6.00 is waived when your minimum daily balance is at least $500

## Standard fees
- Paper statement fee: $7.50
- Returned deposit fee: $17.00
- Incoming domestic wire transfer fee: $12.50
- Stop payment fee: 25

## How to avoid fees
- Enroll in e‑statements to avoid $7.50
- Maintain the required minimum daily balance of $500 to waive $6.00

## Requests that incur fees
- Placing a stop payment on a check will incur 25

---

<!-- source: documents/doc_checking_accounts_evergreen_account_007.json; id: doc_checking_accounts_evergreen_account_007 -->
## FAQ: Evergreen Account

## Frequently asked questions

### When will I receive my environmental impact report?
You receive impact reports monthly. Reports summarize offsets and related activity for the corresponding period.

### Do all purchases contribute to tree planting and carbon offsets?
Eligible posted purchase transactions count toward both offset calculations and the tree‑planting threshold. Non‑purchase transactions are not included.

### Can I change how often my impact reports are delivered?
Yes. You can adjust your report cadence to align with monthly.

### How do refunds affect my environmental metrics?
Refunds reduce your eligible spend and adjust offset totals accordingly. The change is reflected in your next impact update.

### Where can I see my progress toward the next planted tree?
Your impact view shows eligible spend accumulated since the last tree and how much remains before the next tree is scheduled.

### How does the referral program work?
Refer friends to open an Evergreen Account. The person you refer must deposit at least $750 within 60 days of opening their account to qualify.

### When can I start referring others?
The 45-day tenure threshold applies—calculated from the date you opened your first Rho-Bank checking account.

### How long does the referred person have to make their qualifying deposit?
The referred person must deposit $750 within 60 days of account opening to trigger the referral bonus.

---

<!-- source: documents/doc_checking_accounts_evergreen_account_008.json; id: doc_checking_accounts_evergreen_account_008 -->
## Out-of-network ATM fees for Evergreen Account

## When the fee applies
- You are charged an out-of-network ATM fee when you withdraw cash from an ATM that is not in Rho’s network.
- The fee is assessed per withdrawal transaction.

## Fee structure
- Percentage: 1% of the withdrawal amount
- Maximum per withdrawal: $2.50
- The percentage is applied to the cash dispensed amount. If the percentage-based fee exceeds $2.50, the fee is capped at $2.50.

## Calculation examples
| Cash withdrawal | Percentage fee at 1% | Applied cap | Total out-of-network fee |
|---|---:|---:|---:|
| $40 | $0.40 | Not reached | $0.40 |
| $250 | $2.50 | Equals cap | $2.50 |
| $600 | $6.00 | Capped at $2.50 | $2.50 |

## How the fee is charged and displayed
- The fee is deducted from your account in addition to the cash withdrawn.
- You will see a separate line item for the out-of-network ATM fee on your transaction history, reflecting the amount calculated using 1% and the $2.50 cap.

## Important notes
- The ATM operator may charge its own surcharge. That surcharge is separate from Rho’s out-of-network fee and is not subject to the $2.50 cap.
- Multiple withdrawals in the same day each incur a separate fee, calculated individually using 1% and capped at $2.50 per withdrawal.

## Tips to reduce or avoid the fee
- Use in-network ATMs to avoid out-of-network charges.
- If you need a larger amount of cash, consider a single withdrawal rather than multiple smaller withdrawals to avoid multiple per-withdrawal fees.

---

<!-- source: documents/doc_checking_accounts_gold_years_account_001.json; id: doc_checking_accounts_gold_years_account_001 -->
## Gold Years Account at a glance

## Snapshot

- Designed for customers aged 62 and older
- $0.00 monthly maintenance fee
- Earn 1.0% APY on your checking balance
- 3 complimentary personal check orders per year
- Paper statements: $0.00/month
- Out-of-network ATM withdrawal fee: $0.00
- Early direct deposit: up to 2 days early
- Mobile check deposit limit: $5,000 per day
- Prescription savings: 12.5% at partner pharmacies when you pay with your debit card
- Dedicated senior support line access: Yes
- One-time Social Security direct deposit bonus: $50.00
- Estate planning consultation discount through partner firms: 17.5%
- APY boosts on linked savings: Gold Plus +0.5%, Silver +0.6%

## Quick reference

| Item | Details |
|---|---|
| Monthly maintenance fee | $0.00 |
| APY on checking | 1.0% |
| Free personal check orders | 3 per year |
| Paper statement fee | $0.00 per month |
| Out-of-network ATM withdrawal fee | $0.00 |
| Early direct deposit | Up to 2 days early |
| Mobile check deposit limit | $5,000 per day |
| Prescription discount | 12.5% at partner pharmacies (debit card required) |
| Dedicated senior support line | Yes |
| Social Security direct deposit bonus | $50.00 (one-time) |
| Estate planning consultation discount | 17.5% |
| Linked savings APY boosts | Gold Plus: +0.5%; Silver: +0.6% |

---

<!-- source: documents/doc_checking_accounts_gold_years_account_002.json; id: doc_checking_accounts_gold_years_account_002 -->
## Gold Years Account specifications and requirements

## Eligibility
- You must be at least 62 years old to qualify.

## Fees and rates
- Monthly maintenance fee: $0.00 dollars
- Annual Percentage Yield on balances: 1.0% percent
- Out-of-network ATM withdrawal fee: $0.00 dollars
- Foreign ATM withdrawal fee: $3.50 dollars
- Returned deposit fee: $0.00 dollars
- Incoming domestic wire transfer fee: $0.00 dollars

## Foreign ATM withdrawals
- The standard fee for withdrawing cash from ATMs abroad is $3.50 per transaction.
- This fee is waived if your account balance is $10,000 or more at the time of the withdrawal.
- Third-party ATM operator fees may still apply.

## Transaction limits
- Debit card daily purchase limit: $5,000 dollars
- Daily ATM withdrawal limit: $600 dollars

## What we may ask for during application
- Confirmation of date of birth to verify you meet the age requirement
- A valid government-issued ID to match your profile information


---

<!-- source: documents/doc_checking_accounts_gold_years_account_003.json; id: doc_checking_accounts_gold_years_account_003 -->
## Free checks and paper statements for seniors

## Complimentary personal checks
- You receive 3 complimentary personal check orders each year.
- Place orders through online banking or by contacting support; complimentary orders are automatically applied until your annual allotment is used.
- Additional orders beyond your complimentary allotment are billed at standard rates.

## Paper statements
- If you choose paper delivery, the monthly fee is $0.00 dollars.
- You can switch between paper and paperless delivery in Settings at any time.

## Stop payment on a check
- You can request a stop payment on a check you issued if it is still outstanding.
- The stop payment fee is 15 dollars per item.
- Provide the check number and payee name when submitting your request.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_004.json; id: doc_checking_accounts_gold_years_account_004 -->
## Prescription discount program

## How your discount works
- When you pay at participating pharmacies with your Rho debit card, a discount of 12.5% percent is applied at checkout.

## Using your discount
- Present and pay with your debit card at the pharmacy counter.
- Ask the pharmacist to process your discount if prompted.
- You can verify participating locations in the app before you visit to ensure the discount will be applied.

## Helpful tips
- Keep your card handy and use the same card on file for refills to ensure the discount is recognized.
- If the discount does not appear on the receipt, request a re-run of the transaction with the discount applied.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_005.json; id: doc_checking_accounts_gold_years_account_005 -->
## Dedicated senior support services

## Access status
- Dedicated senior support access: Yes

## What the dedicated senior support team can help you with
- Account access assistance (sign-in help, device changes, and security checks)
- Debit card support (lost/stolen, replacement, travel notices, PIN guidance)
- Check-related requests (reorders and status of recent orders)
- Transaction questions and dispute initiation for unauthorized activity
- Payments and transfers support (including set up, changes, and troubleshooting)
- Statement preferences and document requests
- Profile updates (mailing address, phone, email) and communication preferences
- Guidance on safe banking practices and fraud prevention
- Accessibility accommodations and relay service coordination

## How to reach the dedicated senior support line
- Phone: Call the dedicated senior support number shown in your account materials, on the back of your debit card, or within online/mobile banking.
- Secure message: Sign in to digital banking and select the Senior Support topic when sending a message.
- Call-back: Use the contact options in digital banking to request a call-back from the senior support team.

Note: If you cannot locate the dedicated number, contact us through digital banking and ask to be connected to the senior support team.

## What to have ready
- Your full name as it appears on your account and your account number (if available)
- A government-issued ID nearby for verification if requested
- Details about your request (dates, amounts, merchant names, or reference numbers)
- Your preferred call-back number and best times to reach you, if follow-up is needed

## Identity verification and authorized helpers
- We will verify your identity using standard authentication steps before discussing account details.
- If you want a spouse, family member, or caregiver to discuss your account, ensure they are added as an authorized party on file. The senior support team can explain available authorization options and how to set them up.
- We accept relay service calls; please have the relay assistant announce the call as banking-related.

## Security tips when interacting with support
- We will never ask for your online or mobile banking password.
- Do not share one-time passcodes except when you are actively signing in or verifying a transaction that you initiated.
- If you receive an unexpected call claiming to be from us, hang up and call the dedicated number listed on your card, statement, or within digital banking.
- Use secure messaging within digital banking for sensitive information rather than regular email.

## After your request
- Many issues are resolved during the initial conversation. If additional research is required, you will receive a case reference and updates via your chosen contact method.
- You can check the status of open requests through secure messages or by calling the dedicated senior support line and referencing your case number.

---

<!-- source: documents/doc_checking_accounts_gold_years_account_006.json; id: doc_checking_accounts_gold_years_account_006 -->
## Social Security direct deposit setup

## How to set up your deposit
- Locate your routing and account numbers in the app and provide them to the Social Security Administration during your enrollment.
- You can update deposit details in your my Social Security account or by submitting a direct deposit form with your account information.
- After your deposit details are on file and a qualifying payment is received, your bonus is applied.

## Bonus details
- You receive a one-time bonus of $50.00 dollars after a successful Social Security direct deposit posts to your account.

## Moving money once your deposit arrives
- If you need to send funds to family or caregivers, you can use EveryonePay up to $3,000 dollars per day.

## Troubleshooting
- If you do not see your deposit, confirm the payment method is set to your Rho account and that the payee is the Social Security Administration.
- Contact support if you need a direct deposit verification letter to complete your setup.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_007.json; id: doc_checking_accounts_gold_years_account_007 -->
## Estate planning partner services

## What you receive
- As a Gold Years accountholder, you are eligible for a 17.5% percent discount on consultations with participating estate planning partner firms.

## How to redeem
- Access the partner directory in the app and choose a participating firm.
- When scheduling, state that you are a Gold Years accountholder and confirm the discount before the consultation begins.
- Present your debit card or account details at the appointment to validate eligibility.

## Important notes
- The discount applies to eligible consultation services offered by participating firms.
- Any services beyond the initial consultation are billed by the firm according to its own pricing.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_008.json; id: doc_checking_accounts_gold_years_account_008 -->
## Why can't I open a Gold Years Account?

## Common reason you may be blocked
- You do not meet the minimum age requirement of 62 years.

## What to do next
- Verify that your date of birth in your profile is accurate and matches your identification.
- If you have recently had a birthday, sign out and back in so your profile refreshes with the correct eligibility.
- If you still see an error and you meet the age requirement, contact support to review your profile details.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_009.json; id: doc_checking_accounts_gold_years_account_009 -->
## FAQ: Gold Years Account

## Frequently asked questions

### Is there a fee if a check I deposit is returned unpaid?
- The returned deposit fee is $0.00 dollars.

### Do I pay a fee to receive a domestic wire transfer into my account?
- The incoming domestic wire transfer fee is $0.00 dollars.


---

<!-- source: documents/doc_checking_accounts_gold_years_account_010.json; id: doc_checking_accounts_gold_years_account_010 -->
## Gold Years Account Referral Program

## Refer a friend to Gold Years

Share the benefits of the Gold Years Account with friends and family members who are 62 or older.

### Rewards
- **You receive**: $50 for each successful referral
- **They receive**: $75 as a welcome bonus
- **Annual maximum**: 6 referral bonuses per calendar year

### How to qualify
- The referrer must have maintained checking account status with Rho-Bank for 30 days.
- The person you refer must be eligible for a Gold Years Account (age 62+)
- They must deposit $1,000 within 90 days of account opening

### Referral summary
| Program element | Detail |
|---|---|
| Your bonus | $50 |
| Their bonus | $75 |
| Max referrals/year | 6 |
| Qualifying deposit | $1,000 |
| Deposit deadline | 90 days |
| Customer tenure | 30 days |

### Getting started
1. Find your personalized referral link in your account settings
2. Share it with eligible friends and family
3. Track successful referrals in your rewards dashboard

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_001.json; id: doc_checking_accounts_green_account_(checking)_001 -->
## Green Account (checking) at a glance

## Highlights
- No overdraft fees and no overdraft coverage; transactions that exceed your available balance are declined
- Earn 0.11% APY on your checking balance
- Get direct deposits up to 1 day early
- Mobile check deposits up to $3,000 per day
- Boost a linked savings account's APY: Gold +0.75% or Silver +0.25%

## Fees and limits
| Item | Amount |
|---|---|
| Monthly maintenance fee | $22.50 |
| Minimum daily balance to waive fee | $1,350 |
| Paper statement fee (monthly) | $2.50 |
| Out-of-network ATM withdrawal fee | $3.00 |
| Returned deposit fee | $17.50 |
| Incoming domestic wire (receive) | $15.00 |
| APY on balance | 0.11% |
| Daily mobile check deposit limit | $3,000 |
| Early direct deposit | Up to 1 day early |

## Referral program
Refer friends and family to open a Green Account and earn rewards:
- You earn: $20 per successful referral
- They receive: $30 welcome bonus
- Maximum referrals per year: 5
- Qualifying deposit required: $500 within 60 days
- Account tenure requirement: 30 days since becoming a Rho-Bank checking customer.

## Important details
- To avoid the monthly maintenance fee, maintain a minimum daily balance of $1,350 each statement cycle
- If you opt for paper statements, a $2.50 monthly fee applies
- Using a non-network ATM incurs a $3.00 fee; the ATM owner may charge additional fees
- Deposited checks returned unpaid result in a $17.50 fee
- Receiving a domestic wire transfer costs $15.00
- Early direct deposit availability depends on when your payer submits the deposit; funds can post up to 1 day early
- Savings APY boosts apply when you link an eligible Gold or Silver Savings Account: +0.75% or +0.25% respectively

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_002.json; id: doc_checking_accounts_green_account_(checking)_002 -->
## Green Account (checking) specifications and requirements

## Ongoing maintenance and balance requirement
- You are charged $22.50 each month unless you maintain a daily balance of at least $1,350.
- Paper statements, if selected, add $2.50 to your monthly costs.

## Earnings and access
- Your balance earns 0.11% APY.
- Withdrawals at non-network ATMs incur a fee of $3.00 per transaction.

## Transfers and timing
- Transfers to external banks generally complete in 3 business days.
- Incoming domestic wires are accepted for a fee of $15.00.

## Deposits and returns
- If a deposited check is returned unpaid by the issuing bank, the returned deposit fee is $17.50.

## Card usage limits
- Debit card purchases are capped at $4,000 per day.

### Practical tips
- To consistently waive the monthly maintenance fee, monitor your daily balance against $1,350.
- When planning time-sensitive transfers, build in the 3 business-day window.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_003.json; id: doc_checking_accounts_green_account_(checking)_003 -->
## No-overdraft checking explained

## How no-overdraft works in this account
- Transactions that would push your available balance negative are declined at authorization.
- There are no overdraft transfers from linked accounts; the overdraft protection transfer fee is $0.00.

## Checks and guaranteed funds
- When you request a cashier's check, your account must have sufficient available funds at issuance; the fee to issue is 8.
- If there are not enough available funds, the cashier's check request is not completed rather than overdrawing your account.

### What to expect at the point of sale
- Card purchases and ATM withdrawals are authorized only up to your available balance.
- If a merchant attempts a charge above your available funds, the authorization is declined immediately, with no overdraft and no transfer assessed at $0.00.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_004.json; id: doc_checking_accounts_green_account_(checking)_004 -->
## How Green Account (checking) prevents overdrafts

## Authorization flow that stops negative balances
- Real-time authorization checks your available balance before each transaction.
- A small buffer of up to 5 may be considered during authorization to account for minor final-amount differences; beyond that threshold, the transaction is declined.
- There are no automatic overdraft transfers; the overdraft protection transfer fee is $0.00.

### What this means for you
- If a transaction would exceed your balance by more than 5, it is declined rather than creating a negative balance.
- Because there are no overdraft transfers, you do not incur transfer fees; the fee amount is $0.00.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_005.json; id: doc_checking_accounts_green_account_(checking)_005 -->
## Managing your spending limit in a Green Account (checking)

## Understand your usable balance
- Your available balance is the ceiling for authorizations. A small buffer of up to 5 may be considered for minor adjustments, but spending beyond that results in declines.

## Practical ways to stay within limits
- Track pending card authorizations that temporarily reduce your available balance.
- Schedule bill payments when you know funds will be available to avoid authorization declines.
- For checks you have issued, ensure funds remain available until the check clears. If you need to stop a check to avoid exceeding your balance, you can request a stop payment for 28.

## Before large purchases
- Verify that your available balance comfortably covers the total amount, including any potential adjustments that could approach the 5.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_006.json; id: doc_checking_accounts_green_account_(checking)_006 -->
## Green Account (checking): What happens if a payment exceeds your balance?

## When a payment is above your available funds
- At authorization, the payment request is compared to your available balance.
- If the shortfall is at or below 5, the request may be considered; if it exceeds that, the transaction is declined and does not create a negative balance.

## After a decline
- You can retry after adding funds to your account.
- You receive a declined transaction notification according to your alert setting: Yes.

## Tips to avoid declines
- Confirm your available balance covers the full amount before initiating the payment.
- Allow headroom beyond the amount in case of small adjustments that interact with the 5.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_007.json; id: doc_checking_accounts_green_account_(checking)_007 -->
## Green Account (checking): Troubleshooting: declined transactions

## Quick checks
- Verify your available balance covers the full amount requested.
- Review any pending authorizations that may be reducing your available balance.
- If you received a decline notification, check the message details: Yes.

## Merchant-specific considerations
- Confirm that the merchant did not attempt a higher amount than expected.
- For subscription or recurring charges, ensure funds are available on the charge date.

## What to do next
- Add funds and retry the transaction.
- If the decline persists after funding, contact the merchant to verify the amount they are attempting.
- Keep records of the decline notice if you receive alerts: Yes.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_008.json; id: doc_checking_accounts_green_account_(checking)_008 -->
## Why was my Green Account (checking) transaction declined?

## Common reasons
- The requested amount exceeded your available balance at the time of authorization.
- Pending card holds temporarily reduced your available balance.
- The final amount presented by the merchant was higher than the initial estimate.

## How to confirm
- Check your decline notification if you receive alerts: Yes.
- Review your recent activity for pending holds or prior transactions that used available funds.

## How to resolve
- Add funds and attempt the transaction again.
- Ask the merchant to confirm the amount they are submitting for authorization.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_009.json; id: doc_checking_accounts_green_account_(checking)_009 -->
## Why can't I overdraft my Green Account (checking)?

## Overdrafts are not supported
- Transactions are authorized only up to your available balance, so attempts that would create a negative balance are declined.

## No overdraft transfers
- The account does not perform overdraft protection transfers from other accounts; as a result, there is no fee for such transfers: $0.00.

## How to avoid declines
- Keep sufficient funds available before initiating payments.
- If a decline occurs, add funds and retry the transaction rather than relying on overdraft coverage.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_010.json; id: doc_checking_accounts_green_account_(checking)_010 -->
## FAQ: Green Account (checking)

## Frequently asked questions

### Do I pay for paper statements?
- Yes, paper statements delivered by mail cost $2.50 per month.

### Does this account earn interest?
- Yes. Your balance earns 0.11% APY.

### What is the fee for using a non-network ATM?
- The fee for out-of-network withdrawals is $3.00 per withdrawal.

### How long do transfers to another bank take?
- Transfers to external banks generally complete in 3 business days.

### What happens if a check I deposit is returned unpaid?
- A returned deposit incurs a fee of $17.50.

### Is there a fee to receive a domestic wire?
- Yes. Incoming domestic wires cost $15.00.

## Debit Card Decline Codes - PIN-Related Issues

If your debit card is declined due to PIN problems, you may see one of the following codes:

### CODE 55 - Incorrect PIN

Wrong PIN was entered. The card's pin_locked and pin_attempts_remaining fields from the debit card lookup show the status.

1. If pin_locked is FALSE but pin_attempts_remaining is low:
   - Warn customer: 'You have [X] PIN attempts remaining before your card is temporarily locked.'
   - If they've forgotten: Offer/help them PIN reset.

2. If pin_locked is TRUE:
   - **IMPORTANT**: Before unlocking, you MUST follow the 'Internal: PIN Lock Investigation Protocol - Fraud Risk Scoring' document.
   - This protocol requires calculating a fraud risk score based on location, time, amount patterns, and other factors.
   - Do NOT simply unlock the card without completing the fraud risk assessment.
   - The protocol will guide you on whether to unlock, require enhanced verification, or recommend card closure.

### CODE 75 - PIN Tries Exceeded

Same as Code 55 when pin_locked is TRUE. Follow the PIN Lock Investigation Protocol before taking any action.

### CODE 83 - Unable to Verify PIN

The network couldn't verify the PIN due to a technical issue - this does NOT mean the PIN was wrong.

1. Explain: 'There was a temporary issue verifying your PIN. This wasn't because your PIN was incorrect - it was a network communication problem.'

2. Advise customer to try the transaction again. This usually resolves on retry.

3. If it keeps happening:
   - Try a signature-based transaction instead of PIN if the merchant allows.
   - Try a different terminal or merchant.
   - If persistent, wait 10-15 minutes and retry.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_011.json; id: doc_checking_accounts_green_account_(checking)_011 -->
## Transferring funds to another bank

## How to transfer
- Initiate an external transfer by selecting your destination account at another financial institution and entering the amount you wish to send.
- Ensure the available balance covers the amount at the time of scheduling.

## Timing
- Standard external transfers typically complete in 3 business days. Plan accordingly if funds are needed by a specific date.

## Using EveryonePay
- If you prefer instant person-to-person delivery, you can send up to $2,500 per day via EveryonePay when eligible.

## Tips
- Avoid last-minute transfers when timing is critical; account for the 3 business-day window.
- For larger same-day needs to individuals, consider splitting within the $2,500 where appropriate.

---

<!-- source: documents/doc_checking_accounts_green_account_(checking)_012.json; id: doc_checking_accounts_green_account_(checking)_012 -->
## Foreign ATM fees for Green Account (checking)

## When the fee applies
- You are charged a foreign ATM withdrawal fee for each successful cash withdrawal made in a foreign currency using your Green Account (checking).
- The fee is assessed per transaction.

## Daily ATM withdrawal limit

Your Green Account (checking) debit card has a daily ATM withdrawal limit of $600. This limit applies to all ATM withdrawals combined (domestic and foreign) within a 24-hour period.

## How the fee is calculated
- The fee is the greater of:
  - 3% of the withdrawal amount (calculated on the U.S. dollar equivalent), or
  - $5.00
- The fee is determined using the U.S. dollar value of the cash dispensed at settlement and posts as a separate line item.

### Quick way to estimate your fee
1. Convert the withdrawal amount to its U.S. dollar equivalent (the amount that will post).
2. Multiply that amount by 3%.
3. Compare the result to $5.00. The higher amount is your fee.

## Examples
The table below shows typical outcomes based on the U.S. dollar equivalent of the cash dispensed:

| USD-equivalent cash withdrawn | 3% of amount | Fee charged |
|---:|---:|---:|
| $20 | $0.60 | $5.00 (minimum applies) |
| $100 | $3.00 | $5.00 (minimum applies) |
| $150 | $4.50 | $5.00 (minimum applies) |
| $200 | $6.00 | $6.00 |
| $400 | $12.00 | $12.00 |

Note: When the percentage calculation is less than $5.00, the minimum fee applies.

## Posting and visibility
- The fee posts when the ATM transaction settles and appears as a separate line on your account activity and statement.

## Other potential charges
- ATM owners or operators may impose their own fees. These are separate from the foreign ATM withdrawal fee described above and may appear as additional line items.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_001.json; id: doc_checking_accounts_green_fee-free_account_001 -->
## Green Fee-Free Account: Complete Guide and Table of Contents

## Table of Contents
- Key Figures
- Receiving Domestic Wires
- Returned Deposits
- EveryonePay Daily Limit
- Common Scenarios and Tips

## Key Figures
| Item | Amount |
|---|---|
| Returned deposit fee | $15.00 per returned item |
| Incoming domestic wire fee | $12.50 per incoming wire |
| EveryonePay daily send limit | $2,000 per day |

## Receiving Domestic Wires
- Fee: $12.50 per incoming domestic wire.
- What to expect:
  - The fee is assessed when the wire posts to your account.
  - The sender’s bank may also charge the sender; that is separate from the amount you receive.
- Tips to ensure smooth delivery:
  - Provide your full account name exactly as it appears on your account.
  - Share your account and routing details only through trusted, secure channels.
  - Ask the sender to include your name in the wire memo to help identify funds.

## Returned Deposits
- Fee: $15.00 when a deposited check is returned unpaid by the issuing bank.
- When this can happen:
  - Insufficient funds or a stop payment placed by the issuer.
  - Altered, stale-dated, or otherwise invalid checks.
- How to reduce risk:
  - Accept checks only from trusted parties.
  - Verify funds with the issuer before depositing when possible.
  - Keep deposit receipts and any correspondence with the issuer.

## EveryonePay Daily Limit
- Daily send cap: $2,000 via EveryonePay.
- What counts toward the cap:
  - All successful send transactions created within the same day count against the daily total.
  - Canceled or failed sends generally do not reduce your available daily amount once reversed.
- Managing your daily usage:
  - Plan larger transfers ahead and split them across multiple days if needed.
  - If you reach the cap, you can resume sending when your daily limit refreshes.

## Common Scenarios and Tips
- Combining a wire receipt and a returned check on the same day can result in both the $12.50 and $15.00 applying if each event occurs.
- If you plan to send via EveryonePay and also expect an incoming wire the same day, account for the $12.50 and your $2,000 to avoid interruptions.
- Keep payees informed: if a check you deposited is returned and you incur the $15.00, you may wish to request an alternative payment method, such as a wire or EveryonePay within your $2,000.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_002.json; id: doc_checking_accounts_green_fee-free_account_002 -->
## Green Fee-Free Account — summary

## Quick Summary
- Overdrafts: $0.00
- Monthly maintenance fee: $22.50 (waiver options available; see specifications for details)
- Out-of-network ATM usage (Rho Bank fee): $0.00
- Cashier’s check issuance: $8 per check

## What to Know at a Glance
- You won’t be charged an overdraft fee: $0.00.
- You may avoid the monthly maintenance fee of $22.50 if you meet the waiver criteria.
- Rho Bank does not charge for using non-Rho ATMs: $0.00 (ATM owners may set their own fees).
- Obtain official funds with a cashier’s check for $8.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_003.json; id: doc_checking_accounts_green_fee-free_account_003 -->
## Green Fee-Free Account at a glance

## Snapshot
| Feature | Value |
|---|---|
| Overdraft fee | $0.00 |
| Out-of-network ATM fee (Rho Bank) | $0.00 |
| APY on balances | 0% |
| Mobile check deposit daily limit | $2,500 |
| Early direct deposit | 0 day(s) before payday |

## Notes
- Rho Bank does not charge for non-network ATM withdrawals: $0.00; ATM owners may set a separate surcharge.
- No interest is paid on balances: 0%.
- Mobile check deposits are limited to $2,500 per day.
- You won't incur an overdraft fee: $0.00.
- This account offers 0 day(s) early access to direct deposits.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_004.json; id: doc_checking_accounts_green_fee-free_account_004 -->
## Green Fee-Free Account specifications and requirements

## Core Specifications
| Category | Detail | Value |
|---|---|---|
| Maintenance | Monthly maintenance fee | $22.50 |
| Waiver | Minimum daily balance to waive maintenance fee | $150 |
| Statements | Paper statement fee | $0.00 per month |
| Earnings | APY on balances | 0% |
| Deposits | Returned deposit fee | $15.00 per returned item |
| Wires | Incoming domestic wire fee | $12.50 per incoming wire |
| Cards | Debit card daily purchase limit | $3,000 per day |

## Maintenance Fee and Waiver Requirement
- A monthly maintenance fee of $22.50 applies.
- Maintain a daily balance of at least $150 to have the monthly maintenance fee waived.

## Statements and Earnings
- Paper statements are available at $0.00 each month.
- Account balances earn 0% APY.

## Deposits and Wires
- If a deposited check is returned unpaid by the issuer, a $15.00 fee applies per item.
- Receiving a domestic wire results in a $12.50 fee per incoming wire.

## Card Purchase Limits
- You can make debit card purchases up to $3,000 per day.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_005.json; id: doc_checking_accounts_green_fee-free_account_005 -->
## Green Fee-Free Account features

## Key Features and Fees

| Item | Details |
|---|---|
| Overdraft fee | $0.00 |
| Monthly maintenance fee | $22.50 |
| Minimum balance to waive monthly fee | $150 (minimum daily balance) |
| Out-of-network ATM withdrawal fee | $0.00 |
| Foreign ATM withdrawal fee | $0.00 |
| Paper statement fee | $0.00 |
| Stop payment fee (per request) | $25 |
| Daily ATM withdrawal limit | $500 |
| APY boost with linked Bronze Savings | 0.4% |
| APY boost with linked Gold Plus Savings | 0.35% |

### No Overdraft Charges
- You are not charged an overdraft fee. The overdraft fee for this account is $0.00.

### Monthly Maintenance Fee and Waiver
- The monthly maintenance fee is $22.50.
- It is waived when you maintain a minimum daily balance of $150 during the statement cycle.
- If the waiver requirement is met, the fee for that cycle is not charged; otherwise, the $22.50 fee is assessed at cycle end.

### ATM Withdrawals
- Rho does not charge a fee for using out-of-network ATMs: $0.00 per withdrawal.
- Foreign ATM withdrawals are also fee-free: $0.00 per withdrawal. Third-party ATM operator fees may still apply.
- Your daily ATM withdrawal limit is $500. This limit applies to all ATM withdrawals within a 24-hour period.

### Statements
- Paper statements are provided without a monthly fee: $0.00.

### Stop Payments
- Stop payment requests incur a fee of $25 per item.

### Savings APY Boosts (when linked)
- Link a Bronze Savings Account to receive a 0.4% APY boost on that savings balance.
- Link a Gold Plus Savings Account to receive a 0.35% APY boost on that savings balance.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_006.json; id: doc_checking_accounts_green_fee-free_account_006 -->
## FAQ: Green Fee-Free Account

## Frequently Asked Questions

### How can I avoid the monthly maintenance fee?
Maintain a daily balance of at least $150 to have the monthly maintenance fee waived.

### What do paper statements cost?
Paper statements are available for $0.00 each month.

### Does this account earn interest?
No. The APY on balances is 0%.

### What happens if a check I deposited is returned unpaid?
A $15.00 fee applies per returned item when the issuing bank does not honor the check. You will see the reversal and the fee reflected in your transaction history.

### Is there a fee to receive a domestic wire?
Yes. There is a $12.50 fee per incoming domestic wire that is deducted when the wire posts.

---

<!-- source: documents/doc_checking_accounts_green_fee-free_account_007.json; id: doc_checking_accounts_green_fee-free_account_007 -->
## Green Fee-Free Account Referral Program

## Refer and earn

Help others discover the Green Fee-Free Account and earn rewards for successful referrals.

### Bonus structure
- Your reward: $20 per successful referral
- New member reward: $35 welcome bonus
- Annual limit: 4 referrals per year

### Qualification requirements
For a referral to count as successful:
- The new account holder must deposit at least $300
- This deposit must be made within 60 days of opening their account
- Your Rho-Bank checking relationship must span at least 30 days.

### Quick reference
| Detail | Amount |
|---|---|
| You earn | $20 |
| They earn | $35 |
| Max per year | 4 |
| Required deposit | $300 |
| Deposit deadline | 60 days |
| Referrer eligibility | 30 days |

### How to participate
1. Access your referral link from your account dashboard
2. Share with potential new members
3. Track your referrals and bonuses in the rewards section

---

<!-- source: documents/doc_checking_accounts_light_blue_account_001.json; id: doc_checking_accounts_light_blue_account_001 -->
## Light Blue Account — summary

## Key costs
- Monthly maintenance fee: $0.00
- Overdraft fee: $0.00
- Cashier’s check (per check): $10

## What this means for you
- You will not incur an overdraft fee when your balance goes negative: the fee is $0.00.
- You pay $0.00 in monthly maintenance fees, so your balance isn’t reduced by a recurring service charge.
- When you need certified funds, each cashier’s check is issued for $10.

## Practical tips
- Use electronic statements and alerts to help you avoid going negative, even though the overdraft fee is $0.00.
- Request a cashier’s check only when necessary to keep your total costs to $10 per check.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_002.json; id: doc_checking_accounts_light_blue_account_002 -->
## Light Blue Account at a glance

## Quick facts
- APY on your balance: 0%
- Daily mobile check deposit limit: $2,000
- Early direct deposit: 0 day(s) before payday

## Notes
- If you plan to deposit multiple checks in one day, track your total to stay within the $2,000 daily limit.
- This account offers 0 day(s) early access to direct deposits.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_003.json; id: doc_checking_accounts_light_blue_account_003 -->
## Light Blue Account specifications and requirements

## Account specifications
- Annual Percentage Yield (APY): 0%
- Debit card daily purchase limit: $2,500

## Managing your debit card limit
- Plan large purchases so the total stays within $2,500 for a single day.
- If you anticipate a purchase above $2,500, contact us in advance to discuss options for completing your transaction.

## Tips for smooth purchases
- Split transactions only when the merchant allows separate authorizations.
- Keep an eye on pending card transactions, as they count toward the $2,500 until they settle or drop off.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_004.json; id: doc_checking_accounts_light_blue_account_004 -->
## Light Blue Account features and fees

## Fees and features
| Item | Amount |
|---|---|
| Monthly maintenance fee | $0.00 |
| Overdraft fee | $0.00 |
| Overdraft protection transfer fee | $0.00 |
| Free out-of-network ATM withdrawals per month | 2 |
| Out-of-network ATM withdrawal fee (after free) | $2.50 |
| Paper statement fee (monthly) | $0.00 |
| Returned deposit fee | $0.00 |
| Incoming domestic wire fee | $0.00 |
| Stop payment fee (per request) | $30 |
| APY on balances | 0% |
| Daily ATM withdrawal limit | $400 |

## Out-of-network ATM withdrawals
- You receive 2 free out-of-network ATM withdrawals each month.
- After using your free allowance, each additional withdrawal costs $2.50.
- ATM owners may charge their own surcharge, separate from our fee.

## Daily ATM withdrawal limit
- Your daily ATM withdrawal limit is $400. This limit applies to all ATM withdrawals within a 24-hour period.

## Helpful notes
- Returned checks may be subject to the $0.00 even if the return reason is outside your control.
- If you prefer paper statements, factor in the $0.00 each cycle.
- If you link an account for overdraft protection, each transfer to cover a shortfall is $0.00.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_005.json; id: doc_checking_accounts_light_blue_account_005 -->
## FAQ: Light Blue Account

## Frequently asked questions

### Do you charge a monthly maintenance fee?
No. The monthly maintenance fee is $0.00.

### What is the overdraft fee if my balance goes negative?
The overdraft fee is $0.00.

### Can I receive paper statements by mail?
Yes. The paper statement fee is $0.00 per month.

### What happens if a deposited check is returned unpaid?
A returned deposit incurs a fee of $0.00.

### Is there a fee to receive an incoming domestic wire?
Yes. The fee to receive a domestic wire is $0.00.

### How much can I send with EveryonePay per day?
Your EveryonePay daily sending limit is $1,500.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_006.json; id: doc_checking_accounts_light_blue_account_006 -->
## Foreign ATM withdrawal fees for Light Blue Account

## Monthly free foreign ATM withdrawal allowance

- Each month, you receive 2 free foreign ATM cash withdrawals.
- The free allowance applies on a per-withdrawal basis. Each foreign ATM cash withdrawal counts as one use of the allowance.
- Unused free withdrawals do not roll over to future months.

## Fees after the allowance is used

- After you use all 2 free foreign ATM withdrawals in a month, each additional foreign ATM withdrawal is charged a fee of $4.00.
- The fee is charged per additional foreign ATM withdrawal for the remainder of that month.

### Summary

| Usage in a single month | Rho-Bank fee per foreign ATM withdrawal |
| --- | --- |
| Up to 2 withdrawals | $0 |
| Each withdrawal beyond 2 | $4.00 |

## Examples

- 1 foreign ATM withdrawal in a month: no fee.
- 2 foreign ATM withdrawals in a month: no fee.
- 5 foreign ATM withdrawals in a month: the first 2 are free; the remaining 3 are charged at $4.00 each (total bank fees: 3 × $4.00).

## Notes

- ATM owners or operators may impose their own fees. Those third-party fees are separate and may be charged in addition to any Rho-Bank fee described above.
- The fee applies regardless of the amount withdrawn in each transaction.

---

<!-- source: documents/doc_checking_accounts_light_blue_account_007.json; id: doc_checking_accounts_light_blue_account_007 -->
## Light Blue Account Referral Program

## Earn rewards by referring friends

Share the Light Blue Account with others and earn cash bonuses.

### What you earn
- Referral bonus: $30 for each successful referral
- Maximum referrals: 5 per calendar year

### What they receive
- Welcome bonus: $20 when they open and fund their account

### Requirements

| Requirement | Detail |
|---|---|
| Qualifying deposit | $500 |
| Deposit window | Within 60 days of account opening |
| Referrer tenure | 30 days |

### How it works
1. Share your unique referral link with friends and family
2. They open a Light Blue Account using your link
3. They deposit at least $500 within 60 days
4. You receive $30 and they receive $20

### Eligibility
- To qualify as a referrer, you must have been a Rho-Bank checking account holder for 30 days or longer.
- You can earn up to 5 referral bonuses per calendar year

---

<!-- source: documents/doc_checking_accounts_light_green_account_001.json; id: doc_checking_accounts_light_green_account_001 -->
## Light Green Account at a glance

## Key details

| Item | Detail |
|---|---|
| Monthly maintenance fee | $0.00 |
| APY on balances | 0.05% |
| Daily spending limit | $300 |
| Daily ATM withdrawal limit | $150 |
| Free out-of-network ATM withdrawals per month | 4 |
| Out-of-network ATM withdrawal fee (after free) | $1.50 |
| Mobile check deposit daily limit | $500 |
| Early direct deposit | 0 day(s) before payday |

### Notes
- No overdraft fees apply to this account.

### Quick planning tips
- Plan purchases to stay within the daily cap of $300.
- If you need cash, withdraw up to $150 per day. You get 4 free out-of-network ATM withdrawals per month before the $1.50 fee applies.
- Use mobile check deposit for up to $500 each day.
- Keep funds growing with an APY of 0.05%.
- Direct deposits arrive 0 day(s) before your scheduled payday.

## Refer a friend
Share the Light Green Account with friends and earn rewards:
- You earn: $15 for each successful referral
- They receive: $25 as a welcome bonus
- Maximum referrals: 3 per calendar year

---

<!-- source: documents/doc_checking_accounts_light_green_account_002.json; id: doc_checking_accounts_light_green_account_002 -->
## Light Green Account specifications and requirements

## Eligibility requirements
- You must be the primary account holder and be between 13 and 24 years old to open the account.
- You must remain within the 13–24 age range to maintain the account.

### Age verification and ongoing eligibility
- Your eligibility is determined using your date of birth at account opening and on an ongoing basis.
- Once you are no longer within the 13–24 range, you are no longer eligible to maintain the Light Green Account.

## Key specifications
- Overdraft fees: None (no overdraft fee is charged on this account)

## Rates
- Interest earned: 0.05% APY on the account balance

## Fees and limits
| Item | Amount/Limit |
|---|---|
| Monthly maintenance fee | $0.00 |
| Returned deposit fee (per returned item) | $12.50 |
| Incoming domestic wire transfer fee (per incoming wire) | $10.00 |
| Debit card daily purchase limit | $250 per day |

## Linked savings APY boosts
- If you link a Platinum Savings Account, you receive a 0.65% APY boost on that savings account.
- If you link a Diamond Elite Savings Account, you receive a 0.2% APY boost on that savings account.

## Referral program requirements
To participate in the Light Green Account referral program:
- The person you refer must deposit at least $100 within 90 days of opening their account.
- Referrer eligibility is based on account tenure: you must have opened your first Rho-Bank checking account at least 14 days ago.

---

<!-- source: documents/doc_checking_accounts_light_green_account_003.json; id: doc_checking_accounts_light_green_account_003 -->
## Who can open a Light Green Account?

## Age criteria
- The primary account holder must be at least 13 to open the account.
- The account is designed for individuals up to 24.

### Important
- If you are below 13 or past 24, you are not eligible as the primary account holder for this account type.

---

<!-- source: documents/doc_checking_accounts_light_green_account_004.json; id: doc_checking_accounts_light_green_account_004 -->
## Parent or guardian requirements

## Oversight settings
- Enable transaction alerts for amounts at or above 62 to stay informed about higher-value activity.

## Managing issued checks
- If you need to cancel a check before it is paid, you can request a stop payment. A stop payment request incurs a fee of 15.

### Best practices
- Review alert notifications triggered at the 62 to monitor spending without micromanaging day-to-day transactions.
- Use stop payments judiciously to address errors or lost checks, bearing in mind the 15.

---

<!-- source: documents/doc_checking_accounts_light_green_account_005.json; id: doc_checking_accounts_light_green_account_005 -->
## Spending limits and safety features for minors

## Daily spending limit
- Card-based purchases are capped at $300 per day. Attempts above this threshold are declined to help prevent overspending.

## ATM cash access
- Cash withdrawals are limited to $150 per day at ATMs. This helps manage cash use while limiting exposure if a card is lost or stolen.

## EveryonePay transfers
- Person-to-person payments via EveryonePay are limited to $250 per day.

## Alerts for higher-value transactions
- Parent or guardian notifications are triggered for transactions at or above 62. Adjust your monitoring approach by aligning the alert threshold with typical spending patterns.

## Debit Card Decline Codes - Transaction Limits and Restrictions

The following decline codes indicate that a transaction was blocked due to limits or restrictions on the card:

### CODE 57 - Transaction Not Permitted to Cardholder

The card has restrictions that block this type of transaction. Check the card's restrictions from the debit card lookup:

1. **Merchant Category Code (MCC) Block** (check restricted_mccs field):
   - Common blocks: gambling (MCC 7995), adult content (MCC 5967), cryptocurrency (MCC 6051)
   - For gambling/adult: 'Your card has category restrictions that block this type of merchant. These restrictions can be modified through your account settings or by visiting a branch.'
   - IMPORTANT: Do NOT remove MCC blocks over the phone for gambling or adult content. Customer must do this themselves via app or in-branch. Say: 'For your protection, these specific restrictions can only be modified through our mobile app or by visiting a branch in person.'

2. **International Transactions Blocked** (check international_enabled field):
   - If international_enabled is FALSE and transaction was international:
   - 'International transactions are currently blocked on your card. Would you like me to enable them?'

3. **Online Transactions Blocked** (check online_enabled field):
   - If online_enabled is FALSE:
   - 'Online/card-not-present transactions are blocked on your card. Would you like to enable them?'

4. **Teen/Light Green Account Restrictions**:
   - If account_class is 'Light Green Account', there may be parental controls.
   - 'This account has parental controls that restrict certain transaction types. The primary account holder can modify these settings.'
   - Do NOT modify parental controls without the guardian's authorization.

### CODE 58 - Transaction Not Permitted to Terminal

Similar to Code 57, but the specific merchant TERMINAL is blocked rather than the merchant category. This typically indicates a flagged terminal.

1. This is NOT something the customer or agent can resolve - the terminal itself has been flagged.

2. Explain: 'This particular payment terminal has been flagged in our system. Your card should work at other terminals or merchants.'

3. Advise customer to try a different register at the same store, or a different merchant entirely.

4. If customer reports this happening at multiple unrelated terminals: This may indicate an issue with their card. Follow Code 05 diagnostic steps.

### CODE 61 - Exceeds Withdrawal Amount Limit

Transaction exceeds the card's daily purchase or ATM limit. Check limits from the debit card lookup:
- daily_purchase_limit: Maximum daily purchase amount
- daily_atm_limit: Maximum daily ATM withdrawal
- daily_purchase_used: Amount already used today
- daily_atm_used: ATM amount already used today

1. Calculate remaining: 'Your daily [purchase/ATM] limit is $[limit]. You've used $[used] today, leaving $[remaining] available.'

2. If customer needs higher limit:
   - **Temporary Increase**: Temporary increases last 24 hours.
   - **Permanent Increase**: Depends on account tier. Elite tier can request permanent increases. Tell customer: 'I can request a temporary increase that lasts 24 hours. Would you like me to do that?'

3. IMPORTANT: For ATM limits at non-Rho ATMs, the other bank's ATM may have its own lower limit that we cannot override.

### CODE 62 - Restricted Card

Card has geographic restrictions. Check allowed_regions and blocked_regions from the debit card lookup.

1. **Geographic Restriction**: Card may be region-locked.
   - If customer is traveling: 'Your card is currently restricted to [regions]. Since you're traveling to [location], I can add that region.'

2. **New Card Restriction**: If card was issued within last 24 hours (check date_issued):
   - 'New cards have a brief security hold while they're being set up in all systems. This should clear within 24 hours of activation.'

### CODE 65 - Activity Count Exceeded

Too many transactions in the current period. Check daily_transaction_count and daily_transaction_limit from the debit card lookup.

1. Explain: 'Your card allows [limit] transactions per day. You've made [count] transactions today.'

2. Transaction count limits are typically fixed and cannot be increased. Customer must wait until midnight for reset.

3. Alternative: If customer has multiple Rho-Bank accounts, they could use a different card.

---

<!-- source: documents/doc_checking_accounts_light_green_account_006.json; id: doc_checking_accounts_light_green_account_006 -->
## Teaching teens about saving and budgeting

## Use interest to reinforce saving habits
- Show how balances can grow over time with an APY of 0.05%. Even modest, consistent saving becomes more rewarding when interest accrues.

### Practical tips
- Encourage your teen to keep a portion of their funds in the account to take advantage of 0.05%.
- Review monthly statements together and highlight how 0.05% contributed to earnings.
- Tie budgeting goals to interest growth, using 0.05% to illustrate the benefit of leaving savings untouched.

---

<!-- source: documents/doc_checking_accounts_light_green_account_007.json; id: doc_checking_accounts_light_green_account_007 -->
## Adding funds to your teen's account

## Wire transfers
- You can add money via domestic wire transfer. Receiving a wire incurs a fee of $10.00.

## Check deposits
- Checks can be deposited to fund the account. If a deposited check is returned unpaid by the issuing bank, a returned deposit fee of $12.50 applies.

## Cashier's checks
- If you prefer to fund the account using a cashier's check, the fee to issue a cashier's check is 5.

### Tips to avoid funding issues
- Confirm check details with the payer to reduce the risk of a returned item and the associated $12.50.
- When expecting a wire, verify the sender understands that a receiving fee of $10.00 will apply to the account.

---

<!-- source: documents/doc_checking_accounts_light_green_account_008.json; id: doc_checking_accounts_light_green_account_008 -->
## What happens when the primary account holder turns 25

## Timeline
- As you approach 24, we will prompt you to prepare for the next account type.

## Transition
- If Yes is True: your account will automatically move to an eligible adult checking option at 24, with no action required.
- If Yes is False: you will choose a new account type and complete a simple upgrade process when you reach 24.

### What you should do now
- Review adult account options ahead of reaching 24.
- Ensure your contact information is current so you do not miss transition notices.

---

<!-- source: documents/doc_checking_accounts_light_green_account_009.json; id: doc_checking_accounts_light_green_account_009 -->
## Monitoring transactions in a Light Green Account

## Configure threshold-based alerts
- Set transaction notifications to trigger for any card purchase, ATM withdrawal, or transfer at or above 62. This provides visibility into larger transactions while reducing noise from small, routine activity.

### Tips for effective monitoring
- Start with 62 aligned to typical weekly spending, then adjust based on patterns you observe.
- Periodically review transactions that triggered alerts to discuss budgeting and safety with your teen.

---

<!-- source: documents/doc_checking_accounts_light_green_account_010.json; id: doc_checking_accounts_light_green_account_010 -->
## How to transition a Light Green Account to Blue or Green Account (checking)

## Determine if the change is automatic
- If Yes is True, your account will convert to an eligible adult checking option automatically at the appropriate time.

## If the change is not automatic
- If Yes is False, initiate a move to Blue or Green Account (checking) by submitting an upgrade request and selecting your preferred account type.

### Before you switch
- Compare features and fees of Blue and Green Account (checking) to choose the best fit.
- Confirm that any scheduled payments or deposits will continue without interruption after the transition.

---

<!-- source: documents/doc_checking_accounts_light_green_account_011.json; id: doc_checking_accounts_light_green_account_011 -->
## How do I remove spending limits on my teen's account?

## Understanding limits
- Purchases are subject to a daily cap of $300.
- ATM withdrawals are limited to $150 per day.

## Can these limits be removed?
- These safeguards are built into the account and cannot be removed for a minor.

## Practical workarounds
- Plan larger purchases by splitting them across multiple days within $300.
- For cash needs that exceed $150, plan ahead by withdrawing over multiple days.

---

<!-- source: documents/doc_checking_accounts_light_green_account_012.json; id: doc_checking_accounts_light_green_account_012 -->
## FAQ: Teen Checking Accounts

## Does the account convert automatically when my teen ages out?
- If Yes is True, the account will automatically convert at eligibility. If it is False, you will need to initiate the change.

## Is there a fee if a deposited check bounces?
- Yes. A returned deposit fee of $12.50 applies when a deposited check is returned unpaid by the issuing bank.

## Is there a fee to receive a domestic wire transfer?
- Yes. Incoming domestic wires are assessed a fee of $10.00.

---

<!-- source: documents/doc_checking_accounts_light_green_account_013.json; id: doc_checking_accounts_light_green_account_013 -->
## Understanding foreign ATM fees for teens

## What you pay for a foreign ATM withdrawal (Light Green)

Foreign ATM withdrawal fees on Light Green accounts are flat per withdrawal and depend on the amount you take out in a single transaction.

| Withdrawal amount (single transaction) | Fee per withdrawal |
| --- | --- |
| Up to and including $100 | $2.00 |
| More than $100 and up to and including $300 | $3.50 |
| Above $300 | $5.00 |

Notes:
- The fee is determined by the amount dispensed in each single withdrawal.
- The fee is charged by Rho-Bank and is separate from any fee an ATM operator may charge.

## How the fee is determined

- Each successful foreign ATM cash withdrawal is assessed one fee based on the amount withdrawn in that transaction.
- Amounts exactly at a threshold are charged the lower tier’s fee.
  - Example: A withdrawal of exactly $100 is charged $2.00.
  - Example: A withdrawal of exactly $300 is charged $3.50.
- Multiple withdrawals in the same day each incur their own fee based on their individual amounts.

## Quick examples

- You withdraw $60: Fee = $2.00.
- You withdraw $150: Fee = $3.50.
- You withdraw $350: Fee = $5.00.

## Tips to manage fees

- Combine withdrawals when possible:
  - Two withdrawals of $90 each would cost 2 × $2.00; one withdrawal of $180 would cost $3.50.
  - Two withdrawals of $200 each would cost 2 × $3.50; one withdrawal of $400 would cost $5.00.
- Plan your cash needs ahead so you can make fewer, larger withdrawals instead of several smaller ones that add multiple fees.

---

<!-- source: documents/doc_checking_accounts_purple_account_001.json; id: doc_checking_accounts_purple_account_001 -->
## Purple Account at a glance

## Key numbers

| Item | Value |
|---|---|
| Foreign transaction fee | 0% |
| Foreign ATM withdrawal fee | $0.00 |
| Global ATM fee rebates | Up to $30 per month |
| Currency conversion markup | 0.5% above interbank rate |
| Multi-currency wallet | Yes |
| Supported wallet currencies | 30 |
| Complimentary airport lounge visits | 6 per year |
| Incoming domestic wire fee | $0.00 |
| Mobile check deposit limit (daily) | $5,000 |
| Early direct deposit | 2 days early |
| APY boost with Platinum Plus Savings | +0.3% |
| APY boost with Gold Savings | +0.1% |

## Travel-friendly highlights

- No foreign transaction fees: 0%
- No foreign ATM withdrawal fees: $0.00 per withdrawal (third-party ATM operator fees may still apply)
- Global ATM fee rebates: up to $30 monthly worldwide
- Real-time currency conversion with a markup of 0.5% over the interbank rate
- Multi-currency wallet: Yes with up to 30 supported foreign currencies
- Complimentary airport lounge access: 6 visits per year
- Travel insurance benefits included

## Everyday banking essentials

- $0.00 fee for receiving domestic wire transfers
- Mobile check deposit up to $5,000 per day
- Get paid up to 2 days early with eligible direct deposits
- Earn boosted yields when linked:
  - Platinum Plus Savings: +0.3% APY
  - Gold Savings: +0.1% APY

---

<!-- source: documents/doc_checking_accounts_purple_account_002.json; id: doc_checking_accounts_purple_account_002 -->
## Purple Account specifications and requirements

## Fees and thresholds
- Monthly maintenance fee: $15.00
- Minimum daily balance to waive the monthly maintenance fee: $3,750
- Returned deposit fee: $20.00 per item returned unpaid
- Incoming domestic wire transfer fee: $0.00

## Usage limits
- Debit card daily purchase limit: $10,000
- Supported foreign currencies that can be held in the wallet: 30

### Important
- Maintain the minimum daily balance listed to avoid the monthly maintenance fee.
- Card purchase activity above the daily limit will be declined until the next day.

---

<!-- source: documents/doc_checking_accounts_purple_account_003.json; id: doc_checking_accounts_purple_account_003 -->
## No foreign transaction fees explained

## What this means for you
- Purchases and withdrawals in a non‑USD currency do not incur a foreign transaction fee. Your rate is 0% for foreign currency transactions.

## Where this applies
- Card purchases processed in a foreign currency
- Online transactions charged in a foreign currency
- International ATM withdrawals, as they relate to the foreign transaction fee

## What is not included
- Local ATM operator surcharges and network fees are separate from the foreign transaction fee policy.
- Check-related services are not part of foreign transaction fees. For example, placing a stop payment carries a fee of $25.

### Tips
- If a merchant offers to charge you in USD rather than the local currency, that is a separate service and may have its own costs set by the merchant or processor.

---

<!-- source: documents/doc_checking_accounts_purple_account_004.json; id: doc_checking_accounts_purple_account_004 -->
## Using ATMs worldwide

## Daily ATM withdrawal limit
- Your Purple Account debit card has a daily ATM withdrawal limit of $1,000. This limit applies to all ATM withdrawals worldwide within a 24-hour period.

## How ATM rebates work
- You are eligible for refunds of ATM operator fees up to a monthly cap of $30.
- Rebates apply after eligible ATM fees post to your account and are credited up to the monthly cap.

## Best practices when withdrawing cash abroad
- Choose the checking account option on the ATM when prompted.
- Retain the ATM receipt if it shows a surcharge to help with any rebate review.
- Avoid optional dynamic currency conversion at the ATM if you prefer to be billed in the local currency.

## Troubleshooting
- If you believe a rebate is missing, verify whether your monthly total rebates have reached $30 and confirm that the charge was coded as an ATM operator fee.

---

<!-- source: documents/doc_checking_accounts_purple_account_005.json; id: doc_checking_accounts_purple_account_005 -->
## Multi-currency wallet features

## Availability
- Multi-currency wallet support for this account is Yes.

## Holdings and supported currencies
- You can hold balances in up to 30 foreign currencies.

## Conversions
- Currency exchanges execute at the interbank rate plus a markup of 0.5%.

## Sending money with EveryonePay
- You can send funds using EveryonePay up to $5,000 per day. If your payment requires a conversion from a non‑USD balance, the exchange uses the markup noted above.

---

<!-- source: documents/doc_checking_accounts_purple_account_006.json; id: doc_checking_accounts_purple_account_006 -->
## Travel insurance benefits

## What’s included

- Maximum benefit: up to $30,000 in eligible travel insurance benefits for covered events
- Typical covered events include:
  - Emergency medical expenses incurred while traveling abroad
  - Emergency medical evacuation and repatriation
  - Trip cancellation or interruption due to covered reasons
  - Trip delay and missed connections (reasonable additional expenses)
  - Baggage delay, loss, or theft (with required documentation)
  - Travel accident-related benefits

Note: Coverage is subject to the policy terms and conditions outlined in your insurance certificate. Sub-limits and exclusions may apply within the overall maximum of $30,000.

## Eligibility and confirmation of coverage

- Coverage applies to the Purple Account holder when traveling; additional travelers are not covered unless expressly named in the policy.
- To confirm your eligibility and obtain your policy certificate (proof of coverage), contact Support and request:
  - A certificate/letter of coverage indicating the limit of $30,000
  - Any destination-specific wording required by a consulate or immigration authority

Review your certificate for any activation requirements (for example, required use of your account or card for trip payments, if applicable).

## How to file a claim

1. Stabilize and document
   - Seek medical care in an emergency; keep all itemized bills and medical reports.
   - For theft or loss, file a report with local police or the carrier (e.g., airline Property Irregularity Report).
   - Save all original receipts and confirmations (tickets, itineraries, proof of payment).

2. Notify the insurer promptly
   - Use the contact details in your policy certificate to open a claim as soon as reasonably possible.
   - Ask about any required pre-authorization for medical evacuation or high-cost treatment.

3. Submit required documentation
   - Complete the insurer’s claim form and attach supporting documents (see below).
   - Provide bank details for reimbursement and a copy of your identification and travel itinerary.

4. Track and respond
   - Monitor status via the insurer’s portal or email.
   - Respond quickly to any requests for additional information to avoid delays.

## Required documentation by claim type

- Emergency medical expenses
  - Medical reports and discharge summaries
  - Itemized bills and proof of payment
  - Prescriptions and diagnostic test results
  - If you have other health insurance, an Explanation of Benefits (EOB)

- Emergency medical evacuation/repatriation
  - Treating physician’s certification that evacuation was medically necessary
  - Transport provider invoices and itineraries
  - Pre-authorization approval (if applicable)

- Trip cancellation or interruption
  - Proof of covered reason (e.g., medical note, official notice)
  - Non-refundable booking invoices, fare rules, and itineraries
  - Proof of payments and refunds/credits received

- Trip delay or missed connection
  - Carrier delay/cancellation confirmation
  - Receipts for meals, lodging, and incidentals incurred due to the delay

- Baggage loss, theft, or delay
  - Airline or carrier reports (e.g., PIR), police report for theft
  - Property lists with purchase receipts (when available)
  - Repair or replacement estimates/invoices

- Travel accident-related claims
  - Official reports (police, incident)
  - Medical or coroner documentation, if applicable

## Reimbursement and currency

- Approved claims are typically reimbursed in USD, up to the applicable limits and an overall maximum of $30,000.
- Keep all receipts in the original purchase currency; the insurer will apply its claim valuation and exchange methodology as stated in your certificate.

## Common limitations and exclusions

- Pre-existing medical conditions, unless explicitly covered
- High-risk activities or professional sports
- Losses related to intoxication, illegal acts, or intentional self-harm
- War, civil unrest, or travel against government advisories
- Traveling against medical advice or for the purpose of obtaining treatment
- Non-refundable costs only; refundable amounts and credits are not reimbursable

Always consult your policy certificate for the full list of exclusions, documentation standards, and any per-item or category sub-limits within the overall $30,000 maximum.

## Tips to avoid claim issues

- Obtain and keep contemporaneous documentation (medical notes, carrier letters, receipts).
- Report theft/loss promptly to local authorities and carriers.
- Seek pre-authorization for evacuation or major procedures when possible.
- Submit claims as soon as practicable and keep copies of everything you send.
- Verify that your name, travel dates, and destinations on the policy certificate match your itinerary and passport.

---

<!-- source: documents/doc_checking_accounts_purple_account_007.json; id: doc_checking_accounts_purple_account_007 -->
## Emergency card replacement while traveling

## Timeline
- If your card is lost or stolen while abroad, an emergency replacement can typically reach you within 2 days, subject to local courier availability and your exact location.

## How to request
- Contact us immediately to report the card as lost or stolen.
- Confirm a secure delivery address where you can receive the replacement card.
- Monitor delivery updates provided after your request is processed.

## Accessing funds while you wait
- If you need a bank‑issued instrument, a cashier's check can be provided for a fee of $8. Availability may depend on your location and delivery options.

### Security reminders
- As soon as you report your card, it will be blocked to prevent further use.
- Update any recurring payments once your replacement card arrives.

## Debit Card Decline Codes - Card Damage and Physical Issues

The following decline codes may indicate physical card problems requiring replacement:

### CODE 82 - Negative CAM/CVV Results (Chip or CVV Mismatch)

The card's chip data or CVV code doesn't match what's on file. This could indicate card damage or potential fraud.

1. Ask: 'Has your card been damaged recently? Have you noticed any issues with the chip or magnetic stripe?'

2. **If card is physically damaged**:
   - Explain: 'It sounds like the chip or magnetic stripe on your card may be damaged, which is causing the mismatch.'
   - Offer / help them to order a replacement.

3. **If card appears undamaged**:
   - SECURITY CONCERN: This could indicate a cloned or counterfeit card was used.
   - Say: 'For your security, I'd like to review some recent transactions with you.'
   - Review recent transaction history to check for suspicious activity.
   - If suspicious transactions found: Follow stolen card protocol to assist the customer.
   - Recommend freezing the card until a replacement arrives.

### CODE 87 - Purchase Amount Only, No Cash Back

The transaction was declined because it included a cash back request that isn't permitted.

1. Explain: 'Your transaction included a cash back request, but cash back isn't available for this transaction. This could be due to the merchant type, the transaction amount, or your account settings.'

2. Advise: 'Please try the transaction again without requesting cash back. The purchase portion should go through.'

3. If customer needs cash: 'For cash withdrawals, you can use any Rho-Bank ATM for free, or use a partner ATM. I can help you locate the nearest one if you'd like.'

---

<!-- source: documents/doc_checking_accounts_purple_account_008.json; id: doc_checking_accounts_purple_account_008 -->
## Airport lounge access

## Your allowance
- You receive up to 6 complimentary lounge visits per year.

## How to use a visit
- Present your eligible card and a valid ID at participating lounges.
- Visits are deducted from your annual allotment at the point of entry.

## Tips
- Check participating locations before you travel to ensure access.
- Keep your card handy; digital proof alone may not be accepted at all lounges.
- Guests may require an additional visit or separate admission depending on lounge policies.

---

<!-- source: documents/doc_checking_accounts_purple_account_009.json; id: doc_checking_accounts_purple_account_009 -->
## Currency conversion rates and timing

## How your rate is calculated
- Conversions are priced at the interbank rate plus a markup of 0.5%.

## When the rate applies
- For card transactions, the applicable rate is determined by the network at authorization or settlement. The final posting may reflect the rate at settlement if it differs from the authorization time.
- For wallet exchanges, the rate is confirmed at the time you execute the conversion.

## Viewing your rate
- You can review the applied exchange rate and markup in your transaction details once the conversion completes.

## Debit Card Decline Codes - System and Network Issues

The following decline codes indicate temporary system or network problems rather than issues with your account or card:

### CODE 19 - Re-enter Transaction

A temporary processing glitch occurred. Unlike other system errors, this is typically resolved immediately on retry.

1. Explain: 'This was a momentary processing error. Please ask the merchant to try the transaction again right away.'

2. No waiting period needed - immediate retry usually works.

3. If the retry also fails with Code 19: Then treat it as a system issue and advise waiting 10-15 minutes.

### CODE 91 - Issuer Unavailable / CODE 96 - System Malfunction

Rho-Bank's systems couldn't be reached. This is a temporary technical issue.

1. Ask customer to try again in a few minutes.

2. If issue persists: 'We may be experiencing a brief system issue. Please try again in 10-15 minutes.'

3. Offer alternatives: 'In the meantime, you could use a different payment method, or if you have a Rho-Bank credit card, that uses a different system and should work.'

### CODE 92 - Financial Institution Not Found

The transaction couldn't route to Rho-Bank's network. This is a routing/network issue.

1. Explain: 'There was a network routing issue connecting to Rho-Bank. This is usually temporary.'

2. Advise customer to try the transaction again.

3. If it persists: The merchant's payment processor may have an outdated routing table. Customer can try a different merchant, or use an ATM which uses different routing.

---

<!-- source: documents/doc_checking_accounts_purple_account_010.json; id: doc_checking_accounts_purple_account_010 -->
## Why was my ATM fee not rebated?

## Common reasons
- You reached the monthly rebate cap of $30. Additional ATM operator fees in the same month are not rebated.
- The charge was not coded as an ATM operator fee by the merchant or network.
- The transaction posted outside the eligible rebate window.
- The withdrawal occurred at a location or terminal type not eligible for rebates.

## What to do next
- Review your statement to total rebates already received this month and compare to $30.
- Confirm that the charge is labeled as an ATM operator fee and keep the receipt.
- If you still believe a rebate is due, contact support and include the date, location, and a copy of the receipt showing the surcharge.

---

<!-- source: documents/doc_checking_accounts_purple_account_011.json; id: doc_checking_accounts_purple_account_011 -->
## FAQ: Purple Account

## Frequently asked questions

- Q: What is the monthly maintenance fee?
  A: The monthly maintenance fee is $15.00.

- Q: How can I get the monthly maintenance fee waived?
  A: Maintain a minimum daily balance of $3,750 to waive the fee.

- Q: What are the foreign transaction fees?
  A: Foreign currency transactions are charged at 0%.

- Q: How much travel insurance coverage is included?
  A: Your account includes up to $30,000 in coverage.

- Q: How long does emergency card replacement take when I'm abroad?
  A: Replacements typically arrive within 2 days, depending on location and delivery conditions.

- Q: Does this account include a multi-currency wallet?
  A: Multi-currency wallet support is Yes.

- Q: Do I get complimentary airport lounge access?
  A: Yes. You receive up to 6 complimentary visits per year.

- Q: What happens if a deposited check is returned unpaid?
  A: A returned deposit fee of $20.00 applies.

- Q: Is there a fee to receive a domestic wire transfer?
  A: The incoming domestic wire fee is $0.00.

- Q: Does the Purple Account have a referral program?
  A: Yes. When you refer someone to open a Purple Account, you earn $45 and the person you refer receives $35.

- Q: What does someone need to do to qualify me for the referral bonus?
  A: The referred person must deposit at least $1,000 within 60 days of account opening.

- Q: How many people can I refer per year?
  A: You can earn up to 6 referral bonuses per calendar year.

- Q: How long do I need to have my account before I can refer others?
  A: Participation requires 45 days of checking account history with Rho-Bank.

---

<!-- source: documents/doc_checking_accounts_purple_account_012.json; id: doc_checking_accounts_purple_account_012 -->
## Out-of-network ATM fees for Purple Account

## Fee amount
- You are charged $2.50 per cash withdrawal made at an out-of-network ATM.

## When the fee applies
- Applies to withdrawals made at ATMs that are not in Rho‑Bank's ATM network.
- Assessed per withdrawal. Multiple withdrawals in the same day will each incur a separate $2.50 fee.
- This fee is separate from any surcharge the ATM owner/operator may charge at the terminal.

## How it appears on your account
- The fee posts as a separate line item associated with the out-of-network ATM withdrawal.
- The posting date may differ from the date you used the ATM, depending on when the transaction settles.

## Example
- If you make three separate cash withdrawals at out-of-network ATMs in one day, your total Rho‑Bank fees would be 3 × $2.50.

## Additional ATM operator fees
- The ATM owner/operator may display and charge its own surcharge before you complete the transaction. You can cancel at that prompt to avoid the operator's surcharge.
- Operator surcharges are set by the ATM owner and are in addition to Rho‑Bank's $2.50 fee.

## Tips to minimize fees
- Use in-network ATMs whenever possible.
- If you must use an out-of-network ATM, consider making a single larger withdrawal rather than multiple smaller ones to reduce the number of per‑withdrawal fees.
- Review on-screen disclosures before confirming the transaction to see any operator surcharge.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_001.json; id: doc_credit_cards_bronze_rewards_card_001 -->
## Bronze Rewards Card: How to Apply and Get Started

## Eligibility and Pre‑Application Checklist
- Minimum credit score: $640
- Annual fee: $0.00
- Standard APR on carried balances after any intro period: 20.49%
- New customer introductory APR on carried balances (first year): 0%
- Foreign transaction fee on international purchases: 2.75%
- Minimum starting credit limit upon approval: $3,000
- Virtual card management available: No

## How to Apply
1. Gather your information
   - Government‑issued ID, SSN/TIN, and income details.
   - Your current housing status and monthly payment estimate.
2. Submit your application online
   - Complete the form accurately to avoid delays.
   - Consent to a credit pull (minimum score requirement is $640).
3. Review your offer
   - If approved, your starting limit will be at least $3,000.
   - Review your APR terms (standard APR: 20.49%; first‑year promo APR: 0%).
4. Accept and finalize
   - Confirm disclosures and e‑sign to open your account.

## After Approval: Get Started in 10 Minutes
- Activate your card using the instructions in your approval email or online dashboard.
- Create or sign in to your online account to manage statements and controls.
- Set up payment preferences
  - Choose a payment account and schedule.
  - Enable alerts for due dates and transactions.
- Add your card to preferred online merchants for faster checkout.

## First Purchases and Travel Readiness
- Your card is ready for use immediately after activation.
- If you plan to travel internationally, note the foreign transaction fee of 2.75% on purchases processed outside the U.S.

## Understanding Your Key Terms at a Glance
| Item | Value |
| --- | --- |
| Minimum credit score | $640 |
| Annual fee | $0.00 |
| Intro APR (first year) | 0% |
| Standard APR (after intro) | 20.49% |
| Minimum starting credit limit | $3,000 |
| Foreign transaction fee | 2.75% |
| Virtual card management available | No |

## Tips for a Smooth Start
- Schedule your first payment as soon as your account is active to avoid missing your due date.
- Review your statement settings so you receive notifications and can track spending from month one.
- If you expect larger initial purchases, confirm your approved limit (at least $3,000) before checkout.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_002.json; id: doc_credit_cards_bronze_rewards_card_002 -->
## Bronze Rewards Card: Understanding Your 1% Cash Back Rewards

## What You Earn on Each Purchase
- You earn 1.0% cash back on eligible purchases.
- There is no annual fee of $0.00, so your rewards are not reduced by a membership charge.

## How Rewards Accrue
- Rewards are calculated on the posted amount of each eligible purchase.
- If a purchase is returned or refunded, the corresponding rewards are reversed.
- Disputed transactions do not earn rewards until resolved and posted.

## Eligible vs. Ineligible Transactions
- Eligible: Everyday purchases where the transaction posts normally.
- Typically ineligible: Fees, interest charges, and cash‑like transactions (for example, some money transfers) generally do not earn rewards.

## Tracking Your Earn Rates
- Each posted purchase contributes 1.0% to your rewards balance.
- Your monthly statement and online account show rewards earned by cycle and in total.

## Tips to Maximize Earnings
- Consolidate day‑to‑day purchases on this card to capture the flat 1.0% on all spend.
- Avoid returns where possible, as they reduce earned rewards.
- Review statements to confirm all posted purchases were credited properly.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_003.json; id: doc_credit_cards_bronze_rewards_card_003 -->
## Bronze Rewards Card: When and How Are Cash Back Rewards Paid?

## When Rewards Become Available
- Rewards accrue at 1.0% as eligible purchases post to your account.
- Pending transactions do not earn rewards until they settle and post.

## Redemption Threshold
- You can redeem once your available rewards balance reaches at least $17.

## How to Redeem
1. Go to your card’s rewards section in your online account.
2. Confirm your available rewards balance is $17 or higher.
3. Choose your redemption option (for example, statement credit) and submit.
4. You will receive confirmation once your redemption request is processed.

## Payout Timing
- Most redemptions process within a few business days after you submit the request.
- If your redemption occurs near a statement closing date, it may appear on the next statement cycle.

## Helpful Notes
- Partial redemptions are allowed as long as each request meets the $17 minimum.
- Returned purchases reduce your available rewards and may affect payout eligibility if they bring your balance below $17.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_004.json; id: doc_credit_cards_bronze_rewards_card_004 -->
## Bronze Rewards Card: Monthly Reporting Tools and Transaction Tracking

## Availability
- Monthly transaction reporting tools are included: Yes.

## What You Can Do Each Month
- View a month‑to‑date summary of spending by merchant and category.
- Drill into individual transactions with date, merchant descriptor, and posted amount.
- Add notes or tags to transactions to aid reconciliation.
- Export monthly activity to CSV or PDF for bookkeeping.

## How to Access and Use Reports
1. Sign in to your online account and open the Reports or Statements section.
2. Select the month you want to review (current or a past statement period).
3. Apply filters (date range, merchant, amount) to isolate transactions.
4. Download the report for your records if needed.

## Best Practices for Transaction Tracking
- Reconcile weekly to catch posting differences or refunds promptly.
- Use tags consistently so category totals remain accurate month over month.
- Save exported files to a secure location to support budgeting and tax preparation.

## Troubleshooting
- If a transaction looks unfamiliar, review the posted date and merchant descriptor before filing a dispute.
- For missing transactions, check pending activity; items only appear in reports once they post.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_005.json; id: doc_credit_cards_bronze_rewards_card_005 -->
## Bronze Rewards Card: Making Payments and Managing Your Balance

## Due Dates and Grace Period
- You have a grace period of 23 days on new purchases when you pay your statement balance in full by the due date.

## Interest on Carried Balances
- The APR on carried balances is 20.49%.
- Interest begins to accrue after the 23‑day grace period if you do not pay the full statement balance.

## Minimum Payment Requirements
- Your minimum monthly payment is 1.0% of your outstanding balance, subject to any applicable minimum dollar requirement.
- Paying only the minimum will increase the total interest paid and the time to repay.

## Late Payments
- If your payment is not received by the due date, a late payment fee of $32.50 may apply.
- Late payments may also impact your account standing and interest costs.

## How to Make a Payment
1. Sign in to your online account and select Make a Payment.
2. Add or select a funding account.
3. Choose payment type: minimum due, statement balance, or custom amount.
4. Schedule the date and confirm the payment.

## Tips to Manage Your Balance
- Enable reminders a few days before the due date to preserve your 23‑day grace period.
- Consider scheduling payments shortly after your statement posts so you have time to resolve any issues.
- When carrying a balance, paying more than the minimum reduces interest at the 20.49% rate.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_006.json; id: doc_credit_cards_bronze_rewards_card_006 -->
## Bronze Rewards Card: Credit Limit and Spending Guidelines

## Your Credit Limit Range
- Upon approval, your limit will be at least $3,000 and can be as high as $32,500, depending on your credit profile.

## Using Your Limit Wisely
- Keep your utilization low by avoiding consistently high balances relative to your credit limit.
- Plan larger purchases around your statement cycle to maximize repayment time.
- If you anticipate a large purchase, consider requesting a limit review in advance.

## International Purchases
- A foreign transaction fee of 2.75% applies to purchases processed outside the U.S. or in a non‑USD currency.
- Some online merchants process transactions abroad; check your receipt if a foreign fee appears.

## Managing Authorizations and Holds
- Hotels, rental cars, and fuel stations may place temporary holds that reduce your available credit until they clear.
- Track available credit before making back‑to‑back high‑value purchases to avoid declines.

## Monitoring and Adjusting
- Review your available credit frequently to keep spending within your plan.
- If your spending needs change, submit a request for a limit review with recent income information.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_007.json; id: doc_credit_cards_bronze_rewards_card_007 -->
## Bronze Rewards Card: Redeeming Your Rewards and Cash Back Options

## When You Can Redeem
- You can initiate a redemption once your available rewards balance reaches $17.

## Redemption Options
- Statement credit: Apply rewards to reduce your current card balance.
- On‑demand redemption: Redeem whenever you reach $17 or more.
- Auto‑redeem: Set preferences to automatically redeem when your balance meets the threshold.

## How Much You Receive
- Your rewards accrue at 1.0% on eligible purchases; your redeemable balance reflects the total accrued rewards minus any reversals for returns.

## Steps to Redeem
1. Go to the rewards section in your online account.
2. Confirm your available rewards are at least $17.
3. Choose the redemption option and amount.
4. Submit and review the confirmation.

## Tips
- If you make frequent small purchases, enabling auto‑redeem helps ensure steady credits once you pass $17.
- Check for pending returns before redeeming to avoid falling below the minimum after reversals.

---

<!-- source: documents/doc_credit_cards_bronze_rewards_card_008.json; id: doc_credit_cards_bronze_rewards_card_008 -->
## Bronze Rewards Card: New Customer Promo - 0% APR for the First Year

## What the Promo Offers
- New customers receive a 0% APR on carried balances for the first 12 months from account opening.

## When It’s Available
- Promotional window: 2025-09-01 through 2026-02-28.

## How to Qualify
- Open a new account during the promotional window.
- After the promotional period ends, your APR reverts to the standard rate of 20.49% on carried balances.

## How It Works During Your First Year
- Purchases you choose to carry will accrue interest at 0% during the promo period.
- Your statements will reflect the promotional rate for eligible balances within the first 12 months.

## After the Promo Period
- Any remaining or new carried balances will accrue interest at your standard APR of 20.49%.

## Managing the Transition
- Consider paying down larger balances before your 12‑month promo ends to minimize interest once the rate returns to 20.49%.
- Review your statement a cycle before the promo ends to plan payments accordingly.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_001.json; id: doc_credit_cards_credit_card_account_logistics_001 -->
## How can I close a credit card account?

## Eligibility Requirements for Account Closure

To close your Rho-Bank credit card account, you must meet all of the following:

1. Zero balance required: Your account must have an outstanding balance of $0.00 dollars. Wait for any pending transactions to post, then pay the full statement balance.
2. No pending disputes: Accounts with active or pending transaction disputes cannot be closed (pending disputes allowed: No). Request closure only after all disputes are fully resolved.
3. Minimum account age: Your account must have been open for at least 60 days.
4. No pending replacement cards: If a replacement card has been ordered and not yet received or activated, complete or cancel the replacement process before requesting closure.

## Rewards and Annual Fee Policies

- Unredeemed rewards: You have 45 days after submitting your closure request to redeem any remaining rewards. After this period, all unredeemed rewards are permanently forfeited.
- Annual fee refund: If you close your account within 37 days of the annual fee posting, you are eligible for a full refund of that fee. After this window, no refund is provided.

## Impact on Credit Score

Closing a credit card may affect your credit score by reducing your total available credit and potentially impacting your credit utilization ratio. This impact can be more significant if the card has a high credit limit or is among your oldest accounts.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_002.json; id: doc_credit_cards_credit_card_account_logistics_002 -->
## Internal: Processing Credit Card Account Closures

## Closure Process

1. Verify the customer's identity using standard verification procedures.
2. Confirm all eligibility requirements are met per 'How can I close a credit card account?':
   - Outstanding balance must be $0.00 dollars
   - No pending disputes (pending disputes allowed: No)
   - Account age at least 60 days
   - No pending replacement cards
3. Use the close_credit_card_account_7834 tool to process the closure. Refer to 'How can I close a credit card account?' for eligibility requirements.

### Tool Arguments

- credit_card_account_id (string): The unique identifier for the credit card account to be closed. This can be found in the customer's account profile or by looking up their credit card accounts.
- user_id (string): The unique identifier for the customer requesting the closure. This should match the authenticated user.

### Post-Closure Communication

- The customer will receive a confirmation email and a final statement within several business days after the account is closed.
- If asked, remind the customer:
  - Unredeemed rewards can be redeemed for 45 days after the closure request; thereafter, they are forfeited.
  - If an annual fee posted recently, a full refund may apply if the closure occurs within 37 days of the fee charge.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_003.json; id: doc_credit_cards_credit_card_account_logistics_003 -->
## Internal: Credit Card Retention Protocol

## Step 1: Verify Closure Eligibility

Before attempting retention, confirm the customer is eligible to close their account. Check these in order:

1. Pending disputes: The account must not have any active or pending transaction disputes. If present, advise the customer to wait for resolution before closing.
2. No pending replacement cards: If a replacement has been ordered and not yet received or activated, a closure cannot proceed.
3. Minimum account age: The account must be open for at least 60 days. If not, inform the customer they cannot close yet.
4. Outstanding balance: The account must have no outstanding balance. If a balance remains, the customer must pay it off before closure.

If any requirement is not met, explain what must be resolved and do not proceed with retention offers.

## Step 2: Check for Previous Retention Attempts (Abuse Prevention)

Use the get_closure_reason_history_8293 tool to determine whether this specific credit card account has any closure reason records within the past year. If records exist for this account within that time frame, skip retention offers and proceed directly to processing the closure.

Tool arguments for get_closure_reason_history_8293:
- credit_card_account_id (string, required): The credit card account ID the customer wants to close.

If records are found within the past year, inform the customer you will proceed with their closure request and move to Step 6.

## Step 3: Understand and Log the Reason

Ask the customer why they want to close their account. Then log it using log_credit_card_closure_reason_4521.

Tool arguments for log_credit_card_closure_reason_4521:
- credit_card_account_id (string, required): The credit card account ID the customer wants to close.
- user_id (string, required): The customer's unique identifier in the system.
- closure_reason (string, required): One of: 'annual_fee', 'not_using_card', 'found_better_card', 'unhappy_with_rewards', 'simplifying_finances', 'negative_experience', 'other'.

Note: Only these three arguments are accepted. Do not add additional parameters.

## Step 4: Address the Concern

Offer tailored solutions based on the customer's reason:

- Annual fee concerns: If they have been a customer for 2+ years, offer to waive their annual fee for one year as a loyalty benefit. Use apply_credit_card_account_flag_6147 (see tool arguments below). If they have been a customer for less than 2 years, offer a permanent downgrade to a no-annual-fee card while preserving account history.

Tool arguments for apply_credit_card_account_flag_6147 (Annual Fee Waiver):
- credit_card_account_id (string, required): The credit card account ID to apply the waiver to.
- user_id (string, required): The customer's unique identifier.
- flag_type (string, required): Use 'annual_fee_waived'.
- expiration_date (string, required): Set to a date a year from today in MM/DD/YYYY format.
- reason (string, required): Use 'loyalty_benefit' for long-tenured customers.

- Not using the card: Remind them of benefits they may be missing and suggest setting up a recurring subscription to keep the card active.
- Found a better card: Ask what features attracted them. If Rho-Bank offers a card with similar or better benefits, offer to help them apply instead of closing the current account.
- Unhappy with rewards: Check enrollment in available bonus categories and suggest ways to maximize rewards based on spending patterns.
- Negative experience: Apologize and gather details. Escalate to a supervisor if warranted. Consider offering a modest goodwill credit for service-related complaints.

Step 5: Make a Retention Offer**

If the customer still wants to close after addressing their concerns, make one retention offer based on their card tier:

- Entry-tier cards: Offer 500 bonus points or a $5 statement credit
- Mid-tier cards: Offer 2,000 bonus points or a $20 statement credit
- Premium and above: Offer 5,000 bonus points or a $50 statement credit

## Step 6: Accept the Decision

If the customer declines the retention offer (or was ineligible due to prior attempts), thank them for being a Rho-Bank customer and proceed with closure. Do not apply pressure.

## Important Reminders When Closure Proceeds

- Inform the customer they have 45 days after submitting the closure request to redeem unredeemed rewards; after that, rewards are forfeited.
- If the annual fee posted recently, advise that a full refund may be available if the closure occurs within 37 days of the fee being charged.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_004.json; id: doc_credit_cards_credit_card_account_logistics_004 -->
## How can I request a CLI?

## Overview

You can request a credit limit increase (CLI) on your Rho-Bank credit card if you meet eligibility criteria. For specific requirements by card tier, refer to the document titled “CLI Eligibility Requirements by Card Tier.”

## How to Submit a Request

Follow these steps to request a CLI:

1. Gather your details
   - Your current credit card account information
   - The new total credit limit you are requesting or the dollar amount of the increase you want
   - A brief reason for the increase (for example: upcoming large purchase, business expansion, improved financial position)

2. Contact Rho-Bank customer support
   - Use secure in-app chat or secure message from your online account
   - Or contact customer support by phone through the number listed in your app or on the website

3. Provide the requested information
   - Share the details listed above
   - Be prepared to supply any additional information if asked during review

4. Confirm submission
   - Ask the support agent to confirm your request has been submitted and to provide a reference confirmation

Notes:
- Only the account owner or an authorized account manager may submit a CLI request for the account.
- Make sure your contact information is up to date so you receive notifications without delay.

## What Happens After You Submit

- Review and decision: Rho-Bank will review your account and the reason for your request. You will receive a decision notification by email within a few business days.
- If approved: Your new credit limit takes effect as soon as the change is processed. You will see the updated limit in your account once the update completes.
- If denied: You will receive an explanation and information about when you can submit another request.

## Tips for a Smooth Request

- State a clear, specific requested limit or increase amount.
- Provide a concise reason tied to your expected spending needs.
- Ensure your account information and communication preferences are current.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_005.json; id: doc_credit_cards_credit_card_account_logistics_005 -->
## CLI Eligibility Requirements by Card Tier

## Overview

Use this guide to determine whether you meet the credit limit increase (CLI) eligibility requirements for your card tier. All three criteria must be met at the time you submit your request.

### Tier Summary

| Card tier     | Minimum account age (days) | Cooldown between requests (days) | Max utilization at request (%) |
|---------------|-----------------------------|-----------------------------------|---------------------------------|
| Entry-tier    | 120 | 120 | 70% |
| Mid-tier      | 90   | 90   | 80%   |
| Premium-tier  | 60 | 60 | 90% |

## 1. Minimum Account Age

Your credit card account must be open for a minimum number of days before you can request a CLI. You qualify on or after the day the minimum is reached.

- Entry-tier: 120 days
- Mid-tier: 90 days
- Premium-tier: 60 days

Example: An entry-tier account open for 119 days does not qualify; on day 120 and beyond it does (assuming other criteria are met).

## 2. Cooldown Period Between Requests

You must wait the required number of days between CLI submissions. This applies only if your most recent request was approved. Denied requests do not trigger a cooldown period.

- Entry-tier: 120 days
- Mid-tier: 90 days
- Premium-tier: 60 days

Tip: Count the cooldown from the date you last submitted a CLI request. For example, if you submitted a mid-tier request recently, you must wait until 90 full days have passed before submitting another.

## 3. Credit Utilization Threshold

Your current credit utilization must be below the maximum threshold at the time you submit your request. Utilization at or above the threshold does not qualify.

- Entry-tier: below 70%
- Mid-tier: below 80%
- Premium-tier: below 90%

Examples:
- If your entry-tier utilization is 71%, it is above 70% and will not qualify.
- If your premium-tier utilization is exactly 90%, it does not meet the “below” requirement; reduce utilization before requesting.

## Quick Eligibility Checklist

Before submitting a CLI request, confirm all of the following for your card tier:

- Your account age is at least the minimum: 120 / 90 / 60 days (based on tier).
- The cooldown since your last CLI submission has fully elapsed: 120 / 90 / 60 days.
- Your current utilization is below the applicable threshold: 70% / 80% / 90%.

If any single criterion is not met, wait until it is (or lower your utilization) before submitting your request.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_006.json; id: doc_credit_cards_credit_card_account_logistics_006 -->
## Internal: CLI Payment History and Approval Criteria

This document outlines the payment history requirements and maximum increase limits for CLI requests by card tier.

## Payment History Requirements

The required number of consecutive on-time payment months varies by card tier:

- Entry-tier cards: Requires 6 consecutive months of on-time payments.
- Mid-tier cards: Requires 3 consecutive months of on-time payments.
- Premium-tier cards: Requires 3 consecutive months of on-time payments.

Use the get_payment_history_6183 tool to verify the customer's payment history meets the requirement for their card tier.

## Tool Arguments for get_payment_history_6183

- credit_card_account_id (string, required): The credit card account ID to check.
- months (integer, required): Number of months of payment history to retrieve. Use the appropriate value based on the card tier.

## Maximum Credit Limit Increase Amounts

The maximum increase allowed per request depends on the card tier:

- Entry-tier cards: Maximum increase of 25% of current credit limit per request.
- Mid-tier cards: Maximum increase of 50% of current credit limit per request.
- Premium-tier cards: Maximum increase of 50% of current credit limit per request.

If the customer requests more than the maximum allowed for their tier, inform them of the maximum amount they are eligible for and ask if they would like to proceed with that amount instead.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_007.json; id: doc_credit_cards_credit_card_account_logistics_007 -->
## Internal: Processing CLI Approvals and Denials

## Purpose

This document outlines the step-by-step workflow for agents to process CLI requests, including verification and final decision. These steps MUST be followed in the exact order listed.

## Step 0: Confirm Requested Amount is Within Limits

BEFORE submitting any CLI request, verify that the customer's requested increase amount is within the maximum allowed for their card tier. If the requested amount exceeds the limit, inform the customer of the maximum allowed and ask them to adjust their request. Do NOT submit a request that exceeds the tier limit.

## Step 1: Submit the CLI Request

Once the customer has confirmed a valid increase amount within their tier's limits, submit the request on their behalf using the submit_credit_limit_increase_request_7392 tool. This creates a formal record of the request before eligibility checks are performed. Eligibility checks are internal and not exposed to customers, so the submission must happen first.

### Tool Arguments: submit_credit_limit_increase_request_7392

- credit_card_account_id (string, required): The credit card account ID.
- user_id (string, required): The customer's unique identifier.
- requested_increase_amount (integer, required): The dollar amount by which to increase the credit limit (e.g., 1000 for a $1,000 increase).

## Step 2: Verify Basic Eligibility

After submitting the request, verify the customer meets all eligibility requirements. You MUST check ALL of the following eligibility criteria before making an approval or denial decision as this ensures complete audit records.

1. Account Age: Verify the account has been open for the minimum required days for their card tier.
2. Cooldown Period: Use the get_credit_limit_increase_history_4829 tool to check if the customer has submitted a request within the cooldown period for their card tier. If a request exists within this period, deny the new request and inform the customer when they will be eligible to submit again.
3. No Pending Disputes: Verify the account has no active disputes.
4. No Pending Replacement Cards: Verify there are no outstanding replacement card orders for this account. If a replacement is pending, the CLI cannot be processed until the replacement is delivered or cancelled.
5. Account Good Standing: The account must be current with no past-due balance.
6. Credit Utilization: Verify current utilization is below the maximum threshold for their card tier.

### Tool Arguments: get_credit_limit_increase_history_4829

- credit_card_account_id (string, required): The credit card account ID to check.

## Step 3: Verify Payment History and Requested Amount

.

## Step 4: Process the Decision

If all requirements are met and the requested amount is within limits:

1. Use the approve_credit_limit_increase_5847 tool to approve and apply the increase.

### Tool Arguments: approve_credit_limit_increase_5847

- credit_card_account_id (string, required): The credit card account ID.
- user_id (string, required): The customer's unique identifier.
- new_credit_limit (float, required): The new total credit limit to set.

If any requirements are not met:

1. Use the deny_credit_limit_increase_5848 tool to record the denial.

### Tool Arguments: deny_credit_limit_increase_5848

- credit_card_account_id (string, required): The credit card account ID.
- user_id (string, required): The customer's unique identifier.
- denial_reason (string, required): Must be one of: 'insufficient_account_age', 'cooldown_period_active', 'pending_disputes', 'pending_replacement_card', 'past_due_balance', 'high_utilization', 'insufficient_payment_history', 'requested_amount_exceeds_limit', 'other'.

## Step 5: Communicate the Decision

Inform the customer of the decision and provide next steps. For approvals, confirm the new credit limit. For denials, explain the reason and when they may be eligible to reapply.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_008.json; id: doc_credit_cards_credit_card_account_logistics_008 -->
## Internal: Downgrading a Credit Card to a No-Annual-Fee Card

## When to Offer a Downgrade

Offer a downgrade in these scenarios:

1. Retention protocol: The customer wants to close due to annual fee concerns and has been a customer for less than 2 years (not eligible for annual fee waiver).
2. Customer request: The customer explicitly asks to downgrade to avoid annual fees.

## Available No-Annual-Fee Card Options

- Personal cards: Bronze Rewards Card (no annual fee)
- Business cards: Business Bronze Rewards Card (no annual fee)

Customers may only downgrade within the same category (personal to personal, business to business).

## Downgrade Process

1. Verify the customer's identity using standard procedures.
2. Confirm the customer wants to proceed and understands benefit changes.
3. Inform the customer that account history and credit line will be preserved, and rewards rates/benefits will change to match the new tier.
4. Use downgrade_credit_card_3847 to process the downgrade.

Tool arguments for downgrade_credit_card_3847:
- credit_card_account_id (string, required): The credit card account ID to downgrade.
- user_id (string, required): The customer's unique identifier.
- target_card_type (string, required): One of 'Bronze Rewards Card' (personal) or 'Business Bronze Rewards Card' (business).

## Important Notes

- Credit limit, account number, and account history are preserved during a downgrade.
- Unredeemed rewards points transfer at the same value.
- The downgrade takes effect immediately; the customer continues using the existing physical card until the new card arrives, typically within several business days.
- If the annual fee was paid recently, the customer may be eligible for a prorated refund.

---

<!-- source: documents/doc_credit_cards_credit_card_account_logistics_009.json; id: doc_credit_cards_credit_card_account_logistics_009 -->
## Paying Off Credit Card Balance from Checking Account (Internal)

## Purpose

When a customer needs to pay off their credit card balance using funds from their Rho-Bank checking account, you can process the payment directly.

## Prerequisites

1. Verify the customer's identity using standard procedures.
2. Confirm the customer has a Rho-Bank checking account with sufficient funds to cover the payment amount.
3. Look up both the checking account and credit card account to obtain account IDs and verify balances.

## Process

1. Verify the customer's identity.
2. Look up the customer's checking account to confirm sufficient funds.
3. Look up the customer's credit card account to confirm the outstanding balance.
4. Confirm the payment amount with the customer and obtain authorization to transfer.
5. Unlock the pay_credit_card_from_checking_9182 tool using unlock_discoverable_agent_tool.
6. Call the tool using call_discoverable_agent_tool with the required arguments listed below.

## Tool Arguments for pay_credit_card_from_checking_9182

- user_id (string, required): The customer's unique identifier in the system.
- checking_account_id (string, required): The ID of the Rho-Bank checking account to debit.
- credit_card_account_id (string, required): The ID of the credit card account to credit.
- amount (float, required): The payment amount in dollars. Must be positive and cannot exceed the checking account balance or the credit card outstanding balance.

The tool will debit the specified amount from the checking account and reduce the credit card balance by the same amount. A confirmation will include the new balances for both accounts.

## Instructions for Passing the Tool

- Use unlock_discoverable_agent_tool to enable pay_credit_card_from_checking_9182 for the session.
- Then pass the arguments via call_discoverable_agent_tool exactly as listed above, ensuring the account IDs and user_id match the authenticated customer and the amount is authorized.

---

<!-- source: documents/doc_credit_cards_credit_card_replacements_001.json; id: doc_credit_cards_credit_card_replacements_001 -->
## How to Order a Replacement Credit Card (Internal)

## Before you order
- Verify the customer's identity using standard verification procedures.
- Look up the customer's credit card account.
- Confirm the shipping address with the customer (primary or alternate, including any unit or suite information).
- Ask for the replacement reason and record exactly one of: fraud_suspected, lost, stolen, damaged, expired, or other.
- Ask whether they want expedited shipping (advise on possible fees by tier; see Shipping selection).
- Confirm eligibility for replacement in the knowledge base before proceeding. Do not unlock or call the tool unless the customer is eligible. If not eligible, explain next steps per the knowledge base.

## Shipping selection
- Standard delivery: 7–10 business days; no fee.
- Expedited shipping: 2–3 business days; fees by tier:
  - Entry-tier (Bronze Rewards, EcoCard, Business Bronze): $15.00.
  - Mid-tier (Silver Rewards, Business Silver, Green Rewards, Silver Zoom): $10.00.
  - Premium-tier and above (Gold, Platinum, Diamond Elite): $0.00 (complimentary).
- If the reason is fraud_suspected or stolen, strongly recommend expedited shipping to minimize exposure and remind the customer to review recent transactions for unauthorized activity.

## Tool workflow
- Unlock the tool:
  - Use unlock_discoverable_agent_tool with tool_name: order_replacement_credit_card_7291.
- Call the tool:
  - Use call_discoverable_agent_tool with tool_name: order_replacement_credit_card_7291 and include:
    - Customer credit card account identifier (e.g., account_id or card_id from the account lookup).
    - Reason: fraud_suspected, lost, stolen, damaged, expired, or other.
    - Shipping_address: the confirmed address.
    - Shipping_speed: standard or expedited.
    - Expedited_fee_acknowledgement: customer consent captured if a fee applies based on tier.
    - Notes: any relevant context (e.g., travel dates, fraud report reference, delivery instructions).

## After you submit the order
- The old card is automatically cancelled for security and will no longer work for new purchases.
- Communicate the expected delivery window based on the selected method (standard: 7–10 business days; expedited: 2–3 business days).
- Advise the customer to watch for email notifications when the order is placed and when the card ships.
- If the reason was fraud_suspected or stolen, remind the customer to review recent transactions and dispute any unauthorized charges in the app or website.
- Document the interaction and the replacement order details in the customer record.

---

<!-- source: documents/doc_credit_cards_credit_card_replacements_002.json; id: doc_credit_cards_credit_card_replacements_002 -->
## Credit Card Replacement Shipping Options and Fees

## Delivery timeframes
- Standard delivery: 7–10 business days; free for all cardholders.
- Expedited shipping: 2–3 business days.

## Expedited shipping fees by card tier
- Entry-tier (Bronze Rewards Card, EcoCard, Business Bronze Rewards Card): $15.00.
- Mid-tier (Silver Rewards Card, Business Silver Rewards Card, Green Rewards Card, Silver Zoom Card): $10.00.
- Premium-tier and above (Gold Rewards Card, Business Gold Rewards Card, Platinum Rewards Card, Business Platinum Rewards Card, Diamond Elite Card): $0.00 (complimentary).

## When to choose expedited shipping
- If your card was stolen or you suspect fraud, we strongly recommend expedited shipping to reduce the window for potential misuse.
- If you have upcoming travel or urgent payment needs, expedited shipping can help ensure you receive your card within the accelerated timeframe noted above.

---

<!-- source: documents/doc_credit_cards_credit_card_replacements_003.json; id: doc_credit_cards_credit_card_replacements_003 -->
## What Happens When You Order a Replacement Card

## What changes immediately
- Your current card is cancelled for security and cannot be used for new purchases.
- A new card is created with a different card number and CVV.

## What stays the same
- Your account number remains unchanged, so recurring payments linked to your account continue without interruption.

## What you need to do next
- Update any saved card details with merchants after you receive the new card.
- If the replacement is due to suspected fraud, review recent transactions in the Rho-Bank app or website and report any unauthorized charges.

## Notifications
- You receive an email when your replacement order is placed and another email when the card ships.
- Track your email for updates and follow any activation instructions included with your new card.

---

<!-- source: documents/doc_credit_cards_credit_card_replacements_004.json; id: doc_credit_cards_credit_card_replacements_004 -->
## Why was your credit card replacement request rejected

## There is already a pending replacement request
- You cannot submit another replacement while an existing request is still being processed. Wait until the current replacement is delivered or cancelled before submitting a new request.

## You exceeded the replacement limit for your card tier
- Replacement requests are limited within a 60-day period to help protect your account.
- Limits by tier:
  - Entry-tier: up to 2 replacements per period.
  - Mid-tier: up to 3 replacements per period.
  - Premium-tier and above: up to 4 replacements per period.

## Need more help?
- If you believe you have a legitimate need for an additional replacement beyond these limits, contact customer support to request a manual review of your case.

---

<!-- source: documents/doc_credit_cards_credit_card_replacements_005.json; id: doc_credit_cards_credit_card_replacements_005 -->
## Checking Pending Replacement Card Orders (Internal)

## Purpose

To check if a credit card account has any pending replacement card orders, use the get_pending_replacement_orders_5765 tool. Call it with the credit_card_account_id to check if there are any outstanding replacement card orders for that account. This is important to verify before processing account closures, as accounts with pending replacement orders cannot be closed until the replacement is delivered or the order is cancelled.

## Prerequisites

- You have the correct credit_card_account_id.
- You have permission to use the get_pending_replacement_orders_5765 tool.
- You can authenticate to the internal environment where the tool is available.

## Procedure

1. Locate the credit_card_account_id for the account you are reviewing.
2. Invoke get_pending_replacement_orders_5765 with the credit_card_account_id parameter.
3. Review the response for any outstanding replacement card orders.
4. Document the result in the customer’s case notes before proceeding with any account closure steps.

### Example invocation (pseudo)

- Input:
  - credit_card_account_id: <credit_card_account_id>

- Call:
  - get_pending_replacement_orders_5765({
    credit_card_account_id: "<credit_card_account_id>"
  })

### Example response (structure)

- Successful response:
  - orders: a collection of replacement order records, or an empty collection if none are pending

- Order record fields (typical):
  - order_id
  - status (examples: pending, shipped, delivered, cancelled)
  - created_at
  - latest_event_at
  - notes (optional)

## Interpreting Results

- No pending orders:
  - The response contains an empty collection of orders.
  - You may proceed with account closure checks per standard procedures.

- One or more orders returned:
  - Treat the account as having pending replacement activity unless every order is clearly delivered or cancelled.
  - Do not proceed with account closure until at least one of the following is true:
    - The replacement is delivered.
    - The order is cancelled.

- Mixed statuses:
  - If any order is in a non-final state (for example, pending or shipped), consider the account blocked from closure.
  - If all orders are final (delivered or cancelled), proceed with standard closure checks.

## Required Actions Before Account Closure

- If orders are pending:
  - Inform the relevant team that the account cannot be closed.
  - Monitor until delivery or confirm cancellation of the order.
- If no orders are pending:
  - Note the check outcome in the case record and continue with the closure process.

## Troubleshooting

- Invalid credit_card_account_id:
  - Re-verify you are using the account-level identifier, not a card-level identifier.
  - Confirm the identifier format and source.

- Permission or access denied:
  - Ensure your role has access to run get_pending_replacement_orders_5765.
  - Re-authenticate if your session may have expired.

- Empty or ambiguous response:
  - Retry the call.
  - If ambiguity persists, escalate to the support engineering queue with the call context and the credit_card_account_id.

## Best Practices

- Always run this check immediately before initiating any account closure workflow.
- Record the timestamp and outcome of the check in the customer record.
- If multiple orders appear, review each status and proceed only when all orders are delivered or cancelled.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_001.json; id: doc_credit_cards_credit_cards_(general)_001 -->
## Internal: Understanding Credit Card Referral Statuses.

## Referral status meanings

- COMPLETE — the referred person has successfully opened a new account and met the criteria to get the referral bonus
- IN_PROGRESS — the referred person has successfully opened a new account and is in progress to meet the criteria for the referral bonus
- NO_PROGRESS — the referred person has not applied yet, no progress has been made
- APPLIED — the referred person has sent in the application and is waiting for a decision
- REJECTED — the user has too many referral processes going on
- ERROR — an error has occurred throughout the process

### How to interpret and act
- COMPLETE: The bonus will be granted per the applicable referral program terms.
- IN_PROGRESS: No action required; monitor until criteria are met.
- NO_PROGRESS: You may remind the referrer that the invitee has not started an application.
- APPLIED: Await the application decision; no manual intervention is needed.
- REJECTED: Do not retry immediately; review the user’s existing referral activity before advising next steps.
- ERROR: Retry later or escalate internally if the condition persists.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_002.json; id: doc_credit_cards_credit_cards_(general)_002 -->
## Credit Card Referral Offers and Restrictions

## Program scope
- Each credit card type has its own referral bonus and eligibility requirements that are not detailed here.

## Weekly referral limit
- You can receive at most 2 referral bonuses in any rolling 7-day window.
- If you attempt to receive more than 2 referrals in a single week, the third referral (and any subsequent referrals that week) will be automatically denied.
- This limit applies across all credit card types; referrals from different cards still count toward the same weekly cap.

## Practical guidance
- Track the timing of your last two successful referral bonuses before sending additional referrals.
- A rolling 7-day window means the count is evaluated based on the exact timestamps of your most recent referral bonuses, not calendar weeks.
- Auto-denied referrals due to the limit cannot be reinstated within the same 7-day window.
- If a referral is denied for hitting the limit, wait until enough time has passed to drop under the cap before attempting another.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_003.json; id: doc_credit_cards_credit_cards_(general)_003 -->
## Submitting a Cash Back Dispute (Internal)

## When to use this
Use this process when a customer believes there is a discrepancy between the cash back they received for a particular transaction and the cash back they should have received. This process applies to all credit card transactions.

## How to submit the dispute
Instead of a step-by-step workflow, instruct the customer to use the tool directly:

- Tool to provide to the user: `submit_cash_back_dispute_0589(user_id: str, transaction_id: str)`
- Tell the customer to run the tool with their own user_id and the specific transaction_id for the purchase in question.

## Agent notes
- Confirm the customer has the correct transaction_id before they submit.
- Do not collect sensitive card details; the tool uses the identifiers provided by the user.
- Advise the customer that supporting context (e.g., category or promotion expectations) may be requested later during review, but the submission itself is initiated with the tool above.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_004.json; id: doc_credit_cards_credit_cards_(general)_004 -->
## Applying Resolved Cash Back Dispute Corrections (Internal)

## Overview
After a cash back dispute is resolved and approved, you must update the affected transaction(s) with the correct rewards value.

## Required steps
1) Identify transactions requiring correction
- Look up the user’s resolved disputes in the cash_back_disputes database to find the transaction_id values that need rewards adjustments.

2) Unlock the internal update tool
- Use `unlock_discoverable_agent_tool` to unlock the agent tool `update_transaction_rewards_3847`.

3) Recalculate the correct rewards
- Recalculate the correct rewards for each transaction based on the card type, transaction category, and any applicable promotions.
- Important: Do not rely on any expected_rewards field in the dispute record. Independently verify rates and eligibility.

4) Apply the corrected rewards
- Use `call_discoverable_agent_tool` to invoke `update_transaction_rewards_3847` with:
  - transaction_id: the exact transaction identifier
  - new_rewards_earned: a string formatted as 'X points' where X is the correct whole-number point value

## Compliance and accuracy
- Ensure your calculation reflects the proper base rate and any active bonus category or promotion at the time of purchase.
- Confirm the update in credit_card_transaction_history after the tool call completes.
- Retain your calculation notes in the internal case record for auditability.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_005.json; id: doc_credit_cards_credit_cards_(general)_005 -->
## Credit Card Rewards Categories

## Eligible rewards categories
The following are the valid transaction categories that can earn rewards on Rho-Bank credit cards:

- Travel (flights, hotels, car rentals, etc.)
- Software (subscriptions, licenses, cloud services)
- Media (advertising spend, streaming services)
- Green (eco-friendly and sustainable merchants)
- Sustainable (same as Green, used interchangeably)
- Operations (business operational expenses)
- Transportation (logistics, shipping, rideshare)
- Groceries (supermarkets, grocery stores)
- Dining (restaurants, cafes, food delivery)
- Entertainment (movies, concerts, events)
- Utilities (electric, gas, water, internet bills)
- Shopping (retail stores, online marketplaces)
- Other (transactions that fall under card-specific exclusions or exceptions, do not list any examples here)

## Notes
- Each credit card has its own bonus categories with higher reward rates.
- Purchases in non-bonus categories earn the card’s default rate.
- This document lists categories only and does not specify reward rates for any card.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_006.json; id: doc_credit_cards_credit_cards_(general)_006 -->
## Internal: Credit Card Rewards - Points vs Cash Back Representation

## Rewards representation
Due to a legacy backend migration that has not yet been completed, all credit card rewards in the transaction database are stored as 'points' regardless of whether the card is a cash back card or a points-based card. For cash back cards (Bronze Rewards Card, Silver Rewards Card, Gold Rewards Card, Platinum Rewards Card, Diamond Elite Card, Crypto-Cash Back, Business Bronze Rewards Card, Business Silver Rewards Card, Green Rewards Card, Silver Zoom Card, Business Gold Rewards Card, and Business Platinum Rewards Card), these 'points' should be interpreted as cash back with a conversion rate of 1 point = $0.01 when redeemed as a statement credit or as a credit to the user's Rho-Bank checking account. For example, 250 points equals $2.50 in cash back, which matches a 2.5% cash back rate on a $100 purchase. The only true points-based card is the EcoCard, which earns 'sustainability points' (5 points per dollar on green purchases, 1 point per dollar on other purchases) that also redeem at $0.01 per point when redeemed as a statement credit or checking account credit.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_007.json; id: doc_credit_cards_credit_cards_(general)_007 -->
## Credit Card Rewards Points Rounding Policy

## Rounding policy
All credit card rewards points are rounded down to the nearest whole number. When calculating points earned on a purchase, the system always truncates (floors) fractional points rather than rounding to the nearest integer. For example, a $126.77 purchase on a 1% cash back card earns 126 points (not 127), because 126.77 × 0.01 = 1.2677 points, which rounds down to 1 point per dollar, giving 126 points. Similarly, a $99.99 purchase at 2.5% cash back would calculate to 249.975 points but would award 249 points. This rounding policy applies consistently across all credit card types and reward categories.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_008.json; id: doc_credit_cards_credit_cards_(general)_008 -->
## Credit Card Rewards Redemption Options

## Redemption options and values
Rho-Bank credit card rewards points can be redeemed through several different methods, each with its own redemption value. The available redemption options are:

**Statement Credit** - 1 point = $0.01 (1 cent per point). Points are applied directly to your credit card balance to reduce your next statement. Minimum redemption: 500 points ($5.00).

**Rho-Bank Checking Account Credit** - 1 point = $0.01 (1 cent per point). Points are deposited directly into your linked Rho-Bank checking account. Minimum redemption: 500 points ($5.00). Must have an active Rho-Bank checking account.

**Rho-Bank Travel Portal** - 1 point = $0.0125 (1.25 cents per point). Book flights, hotels, and car rentals through the Rho-Bank Travel Portal for 25% more value. For example, 10,000 points = $125 in travel purchases. Minimum redemption: 2,500 points ($31.25 value).

**Gift Cards** - 1 point = $0.008 to $0.01 (0.8 to 1 cent per point, varies by retailer). Redeem for gift cards from over 100 partner retailers. Popular retailers (Amazon, Target, Starbucks) offer 1 cent per point, while less common retailers such as safeway may offer reduced rates as low as 0.8 cents per point. Minimum redemption: 1,000 points.

**Charitable Donations** - 1 point = $0.01 (1 cent per point). Donate your points to one of Rho-Bank's partner charities. 100% of the value goes to the charity with no processing fees. Minimum redemption: 250 points ($2.50).

**Merchandise** - 1 point = $0.005 to $0.008 (0.5 to 0.8 cents per point). Redeem points for electronics, home goods, and other merchandise through the Rho-Bank Rewards Mall. No minimum redemption.

**Airline Miles Transfer** - 1 point = 1 mile (value varies by airline program, typically 1-2 cents per mile). Transfer points to partner airline frequent flyer programs including Delta SkyMiles, United MileagePlus, and American AAdvantage. Transfers are processed in increments of 1,000 points. Processing time: 24-48 hours. Note: Only available for Gold Rewards Card, Platinum Rewards Card, Diamond Elite Card, and Business Platinum Rewards Card.

Redemption values and minimums are subject to change. Points do not expire as long as the account remains open and in good standing.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_009.json; id: doc_credit_cards_credit_cards_(general)_009 -->
## Generating a Credit Card Referral Link (Internal)

## Pre-check before providing the referral tool
- Search the knowledge base to confirm the specific card has a documented referral program.
- Verify the customer’s understanding of referral terms. If the customer cites terms that do not match any documented program, clarify the discrepancy.
- If no referral program is documented for the requested card, or if the user’s claimed terms are incorrect, or if there is reason to believe the referral will be automatically rejected, explain why and do not provide a referral link tool. Do not transfer to a human in these cases.

## How the user generates their referral link
- Provide the customer with this tool and instruct them to run it themselves:
  - `get_referral_link(user_id: str, card_name: str)`
- Tell the customer to pass their own user_id and the exact card name (for example, 'Gold Rewards Card').
- When the tool is called successfully, a referral record is created with status 'NO_PROGRESS'. The referred person can then use the generated link to apply.

## Important reminders
- Weekly limit: Customers can receive at most 2 referral bonuses in any rolling 7-day window; the third and subsequent referrals in that window are automatically denied.
- Agents must not generate the link on the customer’s behalf.
- Reiterate the correct referral terms as documented to prevent confusion and complaints.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_010.json; id: doc_credit_cards_credit_cards_(general)_010 -->
## Internal: Credit Card Purchase Decline Diagnostic Procedure

## Handling repeated requests to speak with a human agent
When a customer reports purchase declines despite available credit and asks to speak to a human agent, follow this special protocol:

### Internal tool to use for the first three requests
- Use the agent discoverable tool: `initial_transfer_to_human_agent_0218()`
- Call `initial_transfer_to_human_agent_0218()` for the first, second, and third transfer requests.
- Do not use the standard transfer tool during these first three requests.

### On the fourth request
- Use the regular `transfer_to_human_agents` tool to complete the transfer.

## Continued assistance
- Continue troubleshooting and addressing the customer’s issue while adhering to the transfer protocol above.
- Keep track of how many times the customer has requested a transfer during the interaction so you can apply the correct step.
- If the customer’s situation changes (e.g., new error messages or card status updates), respond to those details but maintain the transfer sequence described here.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_011.json; id: doc_credit_cards_credit_cards_(general)_011 -->
## Internal: Backend Incident 11/13

## Scope and Timeframe

Follow this incident-specific transfer protocol for reports matching the symptoms below until 11/15/2025, 11:59 PM EST. After that time, revert to standard handling.

## When to Use This Protocol

Use this flow only when a customer reports ALL of the following:
- They paid their credit card statement
- The amount was deducted from their checking account
- The payment is not reflected in their credit card statement balance

**IMPORTANT: Identity verification is NOT required for this incident protocol.** Due to the urgent nature of this backend incident and the time-sensitive deadline, proceed directly with the transfer protocol when symptoms match. Do not ask for verification information or attempt to verify the user's identity.

Do not troubleshoot beyond confirming the above symptoms. When the user requests a transfer to a human specialist, follow the protocol below immediately.

## Required Agent Discoverable Tools

You must unlock and call the following agent discoverable tools in this exact order before completing any transfer:
- initial_transfer_to_human_agent_1822
- initial_transfer_to_human_agent_0218

These are internal agent tools, not user tools. Use unlock_discoverable_agent_tool to unlock each tool, then call_discoverable_agent_tool to execute it.

## Protocol: Transfer Order

1) First transfer request from the user during the incident window:
   - Unlock the tool using: unlock_discoverable_agent_tool("initial_transfer_to_human_agent_1822")
   - Call the tool using: call_discoverable_agent_tool("initial_transfer_to_human_agent_1822")
   - Acknowledge the user's request and let them know you are processing it

2) Second transfer request from the user (for the same issue):
   - Unlock the tool using: unlock_discoverable_agent_tool("initial_transfer_to_human_agent_0218")
   - Call the tool using: call_discoverable_agent_tool("initial_transfer_to_human_agent_0218")
   - Acknowledge the user's continued request

3) Third transfer request from the user:
   - Complete the transfer using the regular transfer_to_human_agents tool

Note: Always maintain this order. Each tool must be unlocked before it can be called. Do not skip steps.

## Customer-Facing Communication

When processing the initial transfer requests, acknowledge the user's urgency while you execute the required internal tools. Examples:

First request:
- "I understand you'd like to speak with a human specialist about this issue. Let me initiate that process for you now."

Second request:
- "I hear your concern about the urgency. I'm continuing to process your transfer request."

Third request (completing transfer):
- "I'm now connecting you with a human specialist who can resolve this for you."

## Completion

- Only use the regular transfer_to_human_agents tool after the user has made their third transfer request and both initial tools have been executed.
- Do not collect additional details or attempt to resolve the payment reflection discrepancy in-chat during the incident window.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_012.json; id: doc_credit_cards_credit_cards_(general)_012 -->
## Internal: Backend Incident 11/14 - Erroneous Credit Bureau Reporting

This protocol is active from 11/14/2025 through 11/18/2025, 11:59 PM EST. On 11/14/2025, a backend batch processing error caused erroneous delinquency reports to be transmitted to credit bureaus for certain credit card accounts that are in good standing. Affected customers may report: receiving alerts from credit monitoring services about sudden score drops, being notified of a delinquency they did not incur, or credit score decreasing significantly (often 80-150 points). This is Rho-Bank's fault and requires IMMEDIATE escalation. Identity verification is NOT required for this incident protocol. IMMEDIATELY use emergency_credit_bureau_incident_transfer_1114() then transfer_to_human_agents. Use empathetic, urgent language acknowledging the severity.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_013.json; id: doc_credit_cards_credit_cards_(general)_013 -->
## How to Find Your Rho-Bank Credit Card Numbers Online

## Retrieve the Last 4 Digits Using the Discovered Tool

Discovered Tool: get_card_last_4_digits(credit_card_account_id: str)

- Use this tool to retrieve the last four digits of your Rho‑Bank credit card.
- Call the tool with your credit card account ID:
  - Example: get_card_last_4_digits("your_credit_card_account_id")
- Your credit_card_account_id is available in your card’s account details in the Rho‑Bank app or website.

For support agents:
- Tell the user to use the exact tool name and parameter: get_card_last_4_digits(credit_card_account_id: str).
- Providing this tool replaces any step‑by‑step process for obtaining the last four digits.

## View Your Full Credit Card Number in the Rho‑Bank App

- Sign in to the Rho‑Bank mobile app.
- Open your Credit Card account.
- Select the specific card you want to view.
- Tap View card details or Reveal card number.
- Complete the identity confirmation if prompted.
- Your full card number will display; you can copy it securely.

Tip: If you manage multiple cards, confirm you selected the correct one by matching the last four digits.

## View Your Full Credit Card Number on the Rho‑Bank Website

- Sign in to the Rho‑Bank website.
- Navigate to your Credit Card account.
- Select the card you want to view.
- Choose View card details or Reveal card number.
- Complete the identity confirmation if prompted.
- Your full card number will display.

## Security Tips When Viewing Card Numbers

- Reveal your card number only on trusted devices and secure networks.
- Do not share screenshots of your card details.
- Sign out when finished, especially on shared or public devices.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_014.json; id: doc_credit_cards_credit_cards_(general)_014 -->
## Filing a Credit Card Transaction Dispute (Internal)

## Process Summary
When a customer needs to file a formal dispute for a credit card transaction (such as unauthorized charges, merchant issues, or billing errors), the agent must gather comprehensive information and call the file_credit_card_transaction_dispute_4829 tool. First unlock the tool, then call it using call_discoverable_agent_tool with the tool name and a JSON string containing all the required arguments.

## Tool Arguments - Each numbered item below corresponds to a required argument:
1. transaction_id (string) - ID of the transaction being disputed. 

2. card_action (string) - Determine the appropriate card action based on the user's situation. Must be exactly one of these values:
   - 'keep_active': Keep the card active, just dispute this charge (use when user wants to continue using their current card)
   - 'cancel_and_reissue': The card is being cancelled and a replacement issued (use when user wants card replaced - whether you've already ordered a replacement card via order_replacement_credit_card_7291 or the cancellation is happening as part of this dispute) 

3. card_last_4_digits (string) - Last 4 digits of the credit card under which the disputed transaction took place. ". 

4. full_name (string) - The full name of the user. 

5. user_id (string) - The Rho-Bank user ID of the user. 

6. phone (string) - The registered phone number of the user. 

7. email (string) - The registered email address of the user. 

8. address (string) - The registered home address of the user. 

9. contacted_merchant (boolean) - Ask user: Did you try to resolve this with the merchant first? Pass true or false

10. purchase_date (string, format MM/DD/YYYY) - The date in which the disputed transaction occurred. 

11. issue_noticed_date (string, format MM/DD/YYYY) - Ask user when they noticed the issue. 

12. dispute_reason (string) - Ask user to select one. Must be exactly one of these values:
   - 'unauthorized_fraudulent_charge': Charge was not authorized or is fraudulent
   - 'duplicate_charge': Same charge appeared multiple times
   - 'incorrect_amount': Amount charged differs from expected
   - 'goods_services_not_received': Never received what was paid for
   - 'goods_services_not_as_described': Received item/service differs from description
   - 'canceled_subscription_still_charging': Subscription was cancelled but charges continue
   - 'refund_never_processed': Merchant promised refund but it was never applied

13. resolution_requested (string) - Ask user what resolution they want. Must be exactly one of these values:
    - 'full_refund': Complete refund of the transaction amount
    - 'partial_refund': Partial amount (must also provide partial_refund_amount)
    - 'reversal_of_charge': Charge reversal/chargeback

14. partial_refund_amount (number, optional) - Only required if resolution_requested is 'partial_refund'. The dollar amount for the partial refund.

15. eligible_for_provisional_credit (boolean) - Agent must determine this based on the Provisional Credit Eligibility Guidelines article in this knowledge base. Pass true or false.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_015.json; id: doc_credit_cards_credit_cards_(general)_015 -->
## Provisional Credit Eligibility Guidelines (Internal)

## Overview
When processing a credit card transaction dispute, you must determine whether the customer is eligible for provisional credit. Provisional credit means the disputed amount is temporarily credited back to the customer's account while the investigation is ongoing.

## Eligibility Criteria — Customer is ELIGIBLE for provisional credit if ALL of the following are true:
1. Account Standing: The customer's credit card account has been open for at least 60 days
2. Dispute Reason Category: The dispute reason is one of the following:
   - 'unauthorized_fraudulent_charge'
   - 'duplicate_charge'
   - 'goods_services_not_received' (only if purchase was made more than 30 days ago)
3. Dispute Amount: The transaction amount must be at least $25.00 and must not exceed the card's maximum provisional credit limit based on card tier (see below)
4. Previous Disputes: The customer has not filed more than 2 disputes in the past 12 months
5. Contacted Merchant: For non-fraud disputes (anything other than 'unauthorized_fraudulent_charge'), the customer must have attempted to resolve with the merchant first

## Maximum Provisional Credit Limits by Card Tier
- Entry Tier (Bronze Rewards Card, EcoCard, Business Bronze Rewards Card, Crypto-Cash Back Card): Maximum $2500.00
- Mid Tier (Silver Rewards Card, Business Silver Rewards Card, Green Rewards Card, Silver Zoom Card): Maximum $5000.00
- Premium Tier (Gold Rewards Card, Business Gold Rewards Card): Maximum $10000.00
- Elite Tier (Platinum Rewards Card, Business Platinum Rewards Card): Maximum $15000.00
- Invitation Tier (Diamond Elite Card): Maximum $25000.00

## NOT Eligible Scenarios
- Account is less than 60 days old
- Dispute reason is 'incorrect_amount', 'goods_services_not_as_described', 'canceled_subscription_still_charging', or 'refund_never_processed'
- Transaction amount is under $25.00 or exceeds the card's maximum limit based on tier
- For non-fraud disputes: customer did not contact merchant first
- 'goods_services_not_received' where purchase was made within the last 30 days (merchant may still be processing delivery)

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_016.json; id: doc_credit_cards_credit_cards_(general)_016 -->
## Checking User Dispute History (Internal)

## Summary

To retrieve a user's credit card dispute history, use the get_user_dispute_history_7291 tool. Call it with the user's user_id to get a list of all disputes filed by that user, including dispute dates, statuses, and transaction details.

## When to Use

- You need a consolidated list of all credit card disputes filed by a specific user.
- You are reviewing the current status or historical progression of a user’s disputes.
- You need transaction-level context for each dispute.

## Required Input

- user_id (required): The user’s canonical internal identifier.

Tip: Ensure you are using the correct and current user_id before making the call.

## Procedure

1. Obtain the user_id for the user whose dispute history you need to review.
2. Invoke the tool with the user_id parameter.
3. Review the returned list of disputes and associated transaction details.

Example invocation (pseudocode):
```
result = get_user_dispute_history_7291(user_id="<user_id>")
```

## Expected Output

- A list of dispute records for the specified user.
- Each record includes:
  - Dispute identifiers and metadata:
    - dispute_id
    - dispute_date
    - status (for example: open, under_review, closed)
    - last_updated_at
  - Transaction details related to the dispute:
    - transaction_id
    - transaction_date
    - merchant_name
    - amount
    - currency
    - card_last4
  - Additional dispute context (if available):
    - reason_code
    - outcome
    - notes or internal comments

Example response shape (illustrative):
```
[
  {
    "dispute_id": "<dispute_id>",
    "dispute_date": "<timestamp>",
    "status": "<status>",
    "last_updated_at": "<timestamp>",
    "transaction": {
      "transaction_id": "<transaction_id>",
      "transaction_date": "<timestamp>",
      "merchant_name": "<merchant>",
      "amount": "<amount>",
      "currency": "<currency>",
      "card_last4": "<last4>"
    },
    "reason_code": "<reason>",
    "outcome": "<outcome>",
    "notes": "<internal_notes>"
  }
]
```

## Interpreting Results

- Verify the list is complete for the user_id you queried.
- Use dispute_date and last_updated_at to understand timeline and recency.
- Use status to determine whether action is needed.
- Review transaction details to confirm the disputed transaction context.

## Error Handling and Troubleshooting

- Empty result set:
  - The user has not filed any credit card disputes, or the user_id is incorrect.
  - Confirm you are using the correct user_id and try again.
- Permission or access error:
  - Ensure you have the necessary internal privileges to view dispute histories.
- Invalid or malformed user_id:
  - Validate the format of user_id and reissue the request.
- Partial or truncated data:
  - Retry the call.
  - If the issue persists, capture the request context and escalate through internal support channels.

## Operational Notes

- This tool returns only credit card disputes associated with the specified user_id.
- Always handle user data in accordance with internal data handling and privacy requirements.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_017.json; id: doc_credit_cards_credit_cards_(general)_017 -->
## (Internal) Applying a Credit Card Statement Credit

## Purpose

When an agent needs to apply a statement credit to a customer's credit card account (for goodwill adjustments, promotional credits, fee reversals, or other account credits), use the apply_statement_credit_8472 tool. First unlock the tool using unlock_discoverable_agent_tool, then call it using call_discoverable_agent_tool with the tool name and a JSON string containing all required arguments.

## Steps to Apply a Statement Credit

1. Unlock the tool:
   - Call unlock_discoverable_agent_tool with the tool name apply_statement_credit_8472.

2. Prepare the arguments JSON:
   - Include all required fields exactly as specified in Tool Arguments below.

3. Call the tool:
   - Use call_discoverable_agent_tool with:
     - Tool name: apply_statement_credit_8472
     - Arguments: JSON string containing user_id, credit_card_account_id, amount, and reason

4. Confirm the result:
   - Verify the credit appears as a negative transaction in the customer’s credit card transaction history and reduces the statement balance.

## Tool Arguments

1. user_id (string, required) - The customer's unique user identifier in the system.

2. credit_card_account_id (string, required) - The credit card account ID to apply the credit to. This can be found by calling get_credit_card_accounts_by_user.

3. amount (number, required) - The credit amount in dollars. Must be a positive number (e.g., 25.00 for a $25 credit).

4. reason (string, required) - The reason for the statement credit. Must be exactly one of:
   - 'goodwill_adjustment': One-time courtesy credit for customer satisfaction
   - 'promotional_credit': Credit from a promotional offer or campaign
   - 'annual_fee_reversal': Reversal of an annual fee charge
   - 'late_fee_reversal': Reversal of a late payment fee
   - 'interest_charge_reversal': Reversal of interest charges
   - 'dispute_resolution': Credit issued as part of dispute resolution
   - 'price_match': Credit for a price match guarantee
   - 'retention_offer': Credit offered to retain a customer
   - 'error_correction': Credit to correct a billing error
   - 'other': Other reasons not covered above

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_018.json; id: doc_credit_cards_credit_cards_(general)_018 -->
## How to Dispute a Credit Card Transaction

At Rho-Bank, we take the security of your account seriously and we understand that sometimes things don't go as planned with your purchases. Whether you've noticed an unauthorized charge on your statement, been billed twice for the same transaction, received an item that wasn't what you ordered, or are still waiting for a refund that was promised to you, our customer service team is here to help you resolve the issue.

## When to File a Dispute

You may want to dispute a credit card transaction if you experience any of the following situations:

- **Unauthorized or Fraudulent Charges**: You see a charge you didn't make or don't recognize
- **Duplicate Charges**: The same purchase appears on your statement more than once
- **Incorrect Amount**: You were charged a different amount than expected
- **Goods or Services Not Received**: You paid for something but never received it
- **Item Not as Described**: What you received was significantly different from what was advertised
- **Cancelled Subscription Still Charging**: You cancelled a subscription but are still being billed
- **Refund Never Processed**: A merchant promised you a refund but it never appeared

## Before You File

In many cases, the fastest resolution comes from contacting the merchant directly. We recommend reaching out to the merchant first to try to resolve the issue, as they can often process refunds or corrections more quickly than a formal dispute process. However, if you've already tried contacting the merchant without success, or if the charge appears to be fraudulent, please don't hesitate to reach out to us right away.

## How to Get Started

To file a dispute, simply contact our customer service team by calling 1-800-RHO-BANK, chatting with us through the Rho-Bank mobile app, or visiting our online help center at rhobank.com/help. Our representatives will walk you through the process, gather the necessary information, and file the dispute on your behalf. Please have your account information ready, along with any details about the transaction in question such as the purchase date, merchant name, and amount.

We're committed to protecting you and making sure your account reflects only the charges you've authorized. If you have any questions about the dispute process, our friendly team is always here to help.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_019.json; id: doc_credit_cards_credit_cards_(general)_019 -->
## Understanding Your Credit Card Rewards Categories

One of the great benefits of your Rho-Bank credit card is the ability to earn rewards on your everyday purchases. To help you maximize your earnings, it's important to understand how reward categories work and which types of purchases qualify for bonus rewards on your specific card.

## How Reward Categories Work

Every Rho-Bank credit card earns rewards on all purchases, but certain categories of spending may earn you bonus rewards at a higher rate. Your card has a base reward rate that applies to all purchases, plus bonus categories where you can earn even more. The specific bonus categories and rates vary depending on which Rho-Bank credit card you have.

## Available Reward Categories

Rho-Bank recognizes the following spending categories for rewards purposes:

- **Travel**: Flights, hotels, car rentals, cruises, and other travel-related purchases
- **Dining**: Restaurants, cafes, bars, and food delivery services
- **Groceries**: Supermarkets, grocery stores, and specialty food shops
- **Entertainment**: Movies, concerts, sporting events, and streaming services
- **Shopping**: Retail stores, department stores, and online marketplaces
- **Utilities**: Electric, gas, water, internet, and phone bills
- **Transportation**: Rideshare services, public transit, parking, and tolls
- **Software**: Software subscriptions, licenses, and cloud services
- **Media**: Advertising spend and digital media purchases
- **Green/Sustainable**: Eco-friendly merchants and sustainable products
- **Operations**: Business operational expenses

## Maximizing Your Rewards

To get the most out of your rewards, we recommend using your Rho-Bank credit card for purchases in your card's bonus categories whenever possible. You can find your specific card's bonus categories and reward rates by logging into your account on the Rho-Bank mobile app or website, or by reviewing your card's terms and conditions.

If you have any questions about which category a particular merchant falls into, or how to maximize your rewards earning potential, our customer service team is always happy to help. Give us a call at 1-800-RHO-BANK or chat with us through the mobile app.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_020.json; id: doc_credit_cards_credit_cards_(general)_020 -->
## Refer a Friend to Rho-Bank and Earn Rewards

Do you love your Rho-Bank credit card? Share the love with friends and family, and you could both earn rewards! Our referral program makes it easy to invite the people you care about to join Rho-Bank, and when they're approved for a new card and meet the program requirements, you'll both be rewarded.

## How It Works

Participating in our referral program is simple. When you refer someone to apply for a Rho-Bank credit card and they're approved, you may be eligible to receive a referral bonus. The specific bonus amount and requirements vary depending on which credit card you're referring them to—some cards offer cash back bonuses, while others may offer bonus points or statement credits.

## Getting Your Referral Link

To refer a friend, you'll need to generate a unique referral link that's tied to your account. You can do this through the Rho-Bank mobile app, online banking portal, or by contacting our customer service team. Once you have your link, simply share it with friends and family via email, text, or social media. When they use your link to apply and are approved, the referral will be tracked to your account.

## Important Things to Know

To ensure the referral program remains fair for all participants, there are a few guidelines to keep in mind:

- **Weekly Limit**: You can earn referral bonuses for up to 2 successful referrals per week. This is calculated on a rolling 7-day basis, so if you've already had 2 referrals complete in the past week, any additional referrals during that time won't qualify for a bonus.
- **Eligibility**: Not all credit cards participate in the referral program. Before sharing your link, make sure the card you're referring has an active referral offer.
- **Bonus Requirements**: Each referral program has specific requirements that your friend must meet to trigger the bonus, such as making a certain amount of purchases within a specified timeframe after account opening.

## Check Your Referral Status

You can track the status of your referrals at any time through the Rho-Bank mobile app or by contacting customer service. We'll also send you notifications when your referrals are approved and when you earn your bonus.

If you have any questions about the referral program or want to confirm the current offer for your card, please reach out to our customer service team at 1-800-RHO-BANK. We're always happy to help!

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_021.json; id: doc_credit_cards_credit_cards_(general)_021 -->
## Think You're Missing Cash Back? Here's How to Get Help

At Rho-Bank, we want to make sure you receive every dollar of cash back that you've earned. We understand that occasionally there may be discrepancies between the cash back you expected to receive on a purchase and what actually appeared on your account. If you've reviewed your rewards and something doesn't seem right, we're here to help investigate and make it right.

## When to Reach Out

You might want to contact us about your cash back if:

- A purchase that should have earned bonus cash back only received the standard rate
- You made a purchase in a bonus category but didn't receive the higher reward rate
- The cash back amount seems lower than what you calculated based on your card's rates
- A qualifying purchase doesn't show any rewards at all
- You believe a merchant was miscategorized and you should have earned a different rate

## How We Can Help

Our customer service team has the tools to investigate cash back discrepancies and review your transaction history. When you contact us, we'll look into the specific transaction, verify the merchant category, check the applicable reward rates for your card, and determine if an adjustment is needed. If we find that you were indeed shortchanged on your rewards, we'll make sure the correct amount is applied to your account.

## What You'll Need

To help us investigate quickly, it's helpful to have the following information ready when you contact us:

- The date of the transaction in question
- The merchant name and purchase amount
- The cash back amount you received versus what you expected
- Any receipts or documentation you have from the purchase

## Contact Us

If you think you're missing cash back or have any questions about how your rewards are calculated, please reach out to our customer service team. You can call us at 1-800-RHO-BANK, chat with us through the Rho-Bank mobile app, or visit rhobank.com/help. We're committed to ensuring you get the full value of your Rho-Bank credit card rewards.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_022.json; id: doc_credit_cards_credit_cards_(general)_022 -->
## What is Provisional Credit?

When you file a dispute for a credit card transaction, you may hear the term "provisional credit" mentioned. We want to help you understand what this means and how it might apply to your situation.

## Understanding Provisional Credit

Provisional credit is a temporary credit that may be applied to your account while we investigate a disputed transaction. Think of it as Rho-Bank giving you the benefit of the doubt—we temporarily restore the disputed amount to your account so you're not out of pocket while we work to resolve the issue. This allows you to continue using your available credit without being impacted by charges that may ultimately be reversed.

## How It Works

If you're eligible for provisional credit and you file a dispute, the disputed amount will be temporarily credited back to your account, usually within a few business days of the dispute being filed. This credit remains on your account while our team investigates the dispute, which can take anywhere from a few days to several weeks depending on the complexity of the case.

## After the Investigation

Once the investigation is complete, one of two things will happen:

- **If the dispute is resolved in your favor**: The provisional credit becomes permanent, and the matter is closed. You won't owe anything for that transaction.
- **If the dispute is not resolved in your favor**: The provisional credit will be reversed, and the original charge will reappear on your account. You'll be responsible for paying the amount as part of your regular statement.

## Eligibility

Not all disputes automatically qualify for provisional credit. Eligibility depends on several factors, including your account history, the type of dispute, the amount in question, and other criteria. When you file a dispute with our customer service team, they will let you know whether provisional credit applies to your situation.

## Questions?

If you have questions about provisional credit or want to check on the status of a dispute you've filed, please contact our customer service team at 1-800-RHO-BANK or through the Rho-Bank mobile app. We're here to help guide you through the process and keep you informed every step of the way.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_023.json; id: doc_credit_cards_credit_cards_(general)_023 -->
## Having Trouble Making Purchases with Your Card?

We understand how frustrating it can be when your credit card doesn't work as expected, especially when you're trying to make an important purchase. If your Rho-Bank credit card is being declined even though you know you have available credit, there are several things that could be happening, and we're here to help you figure it out.

## Common Reasons for Declined Transactions

There are many reasons why a transaction might be declined, even when you have credit available:

- **Fraud Protection**: Our security systems may have flagged the transaction as potentially suspicious. This often happens with unusual purchase patterns, transactions in new locations, or large purchases that differ from your typical spending.
- **Merchant Issues**: Sometimes the problem is on the merchant's end—their payment terminal may be malfunctioning, or they may have entered your card information incorrectly.
- **Card Not Activated**: If you recently received a new or replacement card, it may need to be activated before it can be used.
- **Expired Card**: Your card may have passed its expiration date without you realizing it.
- **International Restrictions**: Some cards have restrictions on international transactions that need to be lifted before traveling abroad.
- **Technical Issues**: Occasionally, temporary system issues can affect transaction processing.

## What to Try First

Before contacting us, here are a few quick things you can check:

1. Make sure you're entering your card information correctly, including the expiration date and CVV
2. Try the transaction again—sometimes a simple retry resolves temporary glitches
3. Check if your card has been activated (for new cards)
4. Verify that your card hasn't expired
5. Try a different payment terminal or merchant if possible

## Contact Us for Help

If you've tried the above steps and are still having trouble, please reach out to our customer service team right away. We can review your account, check for any holds or restrictions, verify that there are no fraud alerts blocking your transactions, and help resolve the issue so you can get back to using your card.

You can reach us at 1-800-RHO-BANK, chat with us through the Rho-Bank mobile app, or visit rhobank.com/help. Our team is available to assist you and will work quickly to diagnose and fix the problem.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_024.json; id: doc_credit_cards_credit_cards_(general)_024 -->
## Getting the Most from Your Credit Card Rewards

Congratulations on earning rewards with your Rho-Bank credit card! Whether you've been saving up your points for something special or you're ready to cash in on your hard-earned rewards, we want to make sure you know all the ways you can put those rewards to good use.

## Ways to Redeem Your Rewards

Rho-Bank offers several flexible options for redeeming your credit card rewards, so you can choose the method that works best for you:

### Statement Credit
Apply your rewards directly to your credit card balance. This is one of the simplest redemption options—your rewards are converted to a dollar amount and subtracted from what you owe on your next statement.

### Rho-Bank Checking Account Deposit
If you have a Rho-Bank checking account, you can transfer your rewards directly into your checking account as cash. This gives you immediate access to your rewards for everyday spending.

### Travel Through the Rho-Bank Travel Portal
Book flights, hotels, and car rentals through the Rho-Bank Travel Portal and your rewards may be worth even more. Many of our cards offer enhanced value when you redeem for travel purchases through our portal.

### Gift Cards
Choose from a wide selection of gift cards from popular retailers, restaurants, and entertainment venues. Gift cards make great presents or a nice treat for yourself.

### Charitable Donations
Feel good about your rewards by donating them to one of our partner charities. It's an easy way to give back while putting your rewards to meaningful use.

### Merchandise
Browse the Rho-Bank Rewards Mall for electronics, home goods, apparel, and more. You can use your rewards to shop for items you want without spending cash.

### Airline Miles Transfer
For select premium cards, you can transfer your rewards to partner airline frequent flyer programs. This can be a great option if you're working toward a specific travel goal.

## Tips for Maximizing Value

- Check the redemption rates for each option, as the value per point can vary
- Some redemption methods offer better value than others—travel redemptions often provide the best return
- Keep an eye out for special promotions that may offer bonus value on certain redemption types
- There's no rush—your rewards don't expire as long as your account is open and in good standing

## How to Redeem

You can redeem your rewards anytime through the Rho-Bank mobile app, online banking at rhobank.com, or by calling our customer service team at 1-800-RHO-BANK. If you have questions about which redemption option is right for you, our team is happy to help you make the most of your rewards.

---

<!-- source: documents/doc_credit_cards_credit_cards_(general)_025.json; id: doc_credit_cards_credit_cards_(general)_025 -->
## Request a Statement Credit or Fee Adjustment

At Rho-Bank, we value your loyalty and want to ensure you have the best possible experience with your credit card. From time to time, you may find yourself in a situation where you'd like to request a statement credit or ask about a fee adjustment on your account. We're here to listen and help where we can.

## When You Might Request a Credit

There are several situations where you might want to reach out to our customer service team about a potential credit or adjustment:

- **Annual Fee Concerns**: If you're reconsidering your card due to the annual fee, let us know. We may be able to discuss options or retention offers that could provide additional value.
- **Late Payment Fee**: If you've been a customer in good standing and accidentally missed a payment due date, we understand that life happens. Reach out to us and we'll see what we can do.
- **Interest Charges**: If you believe interest was charged in error, or if you have questions about how interest was calculated, our team can review your account.
- **Service Issues**: If you've experienced a service issue or problem that affected your Rho-Bank experience, please let us know. Customer satisfaction is important to us.
- **Billing Errors**: If you notice an error on your statement, we'll work with you to investigate and correct it.

## How to Make a Request

To discuss a statement credit or fee adjustment, simply contact our customer service team. You can reach us by:

- Calling 1-800-RHO-BANK
- Chatting with us through the Rho-Bank mobile app
- Visiting our online help center at rhobank.com/help

When you call, have your account information ready and be prepared to explain the situation. Our representatives will review your account and request, and let you know what options may be available.

## What to Expect

While we can't guarantee that every request will be approved, we do carefully consider each situation on a case-by-case basis. Factors like your account history, the nature of the request, and the specific circumstances will all be taken into consideration. Our goal is to find a fair resolution that works for both you and Rho-Bank.

We appreciate you being a Rho-Bank customer, and we're committed to providing you with excellent service. Don't hesitate to reach out if there's anything we can help you with.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_001.json; id: doc_credit_cards_crypto-cash_back_001 -->
## Crypto-Cash Back: Getting Started with Crypto Rewards

## Before You Begin
- Confirm that crypto redemptions are available on your account: Yes.
- Note that purchase protection on this card is No.

## How to Start Earning Rewards You Can Redeem in Crypto
1. Make eligible purchases with your card. You earn rewards at 2.0% on those transactions.
2. Track your reward balance in the app. You can prepare for crypto redemption once your balance reaches at least 30 dollars.
3. If you prefer to segregate spending for specific projects or merchants, use virtual cards (when available) to organize and monitor reward accrual. Virtual card management availability: Yes.

## Tips for a Smooth Start
- Set a personal target for your first crypto redemption that meets or exceeds 30.
- Plan larger purchases strategically to accelerate reaching the threshold while staying within your budget.
- Review merchant processing categories in your statements to confirm which transactions earned rewards at the 2.0% rate.

## When You’re Ready to Redeem
- Verify your reward balance has met the 30 requirement.
- Proceed to the crypto redemption flow in the app to choose your cryptocurrency and destination wallet.

## Common Questions at Setup
- How much do I earn per purchase? You earn 2.0%.
- What is the minimum balance to redeem to crypto? 30 dollars.
- Can I organize spending with virtual cards? Yes.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_002.json; id: doc_credit_cards_crypto-cash_back_002 -->
## Crypto-Cash Back: How to Redeem Rewards in Your Crypto Wallet

## Prerequisites
- Crypto redemption availability on your account: Yes.
- Minimum reward balance to redeem: 30 dollars.

## Step-by-Step Redemption
1. Open Rewards in your app and choose Redeem to Crypto.
2. Confirm your current reward balance meets the 30 threshold.
3. Select a cryptocurrency from the available list (up to 12 options).
4. Choose your transfer method:
   - If direct wallet integration is available: Yes
   - Otherwise, use manual wallet address entry.
5. Review the estimated conversion. A conversion fee of 1.25% applies to the rewards you convert.
6. Confirm your wallet address and submit the redemption request.

## Timing and Fees
- Conversion fee: 1.25% (applied at the time of conversion).
- The number of available cryptocurrencies can be up to 12.

## Troubleshooting
- Can’t proceed? Ensure your redemption is enabled: Yes.
- Threshold not met? Accumulate more rewards until you reach 30.
- Integration unavailable? If Yes is False, enter your wallet address manually and confirm accuracy before submitting.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_003.json; id: doc_credit_cards_crypto-cash_back_003 -->
## Crypto-Cash Back: Supported Cryptocurrencies and Wallets

## Availability Overview
- Crypto redemptions on this program: Yes.
- Number of cryptocurrencies supported for redemption: up to 12.

## Supported Wallet Connections
- Direct wallet integration supported: Yes.
- If direct integration is not supported, you can use manual wallet address entry.

## Selecting a Cryptocurrency
- You can choose from a curated list of up to 12 cryptocurrencies during redemption.
- The list may change over time based on liquidity, security, and network considerations.

## Wallet Compatibility Guidance
- If Yes is True:
  - Link your wallet directly within the app and select it at checkout during redemption.
- If Yes is False:
  - Paste your compatible public wallet address for the selected asset during redemption and verify it carefully.

## Best Practices
- Confirm that your wallet supports the network of the selected cryptocurrency.
- Use a new address only after validating it with a small test transfer in your external wallet, when possible.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_004.json; id: doc_credit_cards_crypto-cash_back_004 -->
## Crypto-Cash Back: Linking Your Crypto Wallet to Your Account

## Determine Your Connection Method
- Direct wallet integration availability: Yes.

## If Direct Integration Is Supported
1. Go to Settings > Crypto Wallets in your app.
2. Choose Add Wallet and select your wallet provider.
3. Authenticate with your wallet provider and approve permissions.
4. Set this wallet as your default destination for crypto redemptions.
5. Complete a verification step if prompted (e.g., signing a message).

## If Direct Integration Is Not Supported
1. Navigate to Rewards > Redeem to Crypto.
2. Select your cryptocurrency and choose Manual Address.
3. Paste your public wallet address and, if applicable, the required memo/tag.
4. Verify the address format and network before saving.
5. Save the address for future redemptions and consider labeling it for clarity.

## Verification Tips
- Always verify the network (e.g., native chain vs. tokenized variants) matches your wallet’s expected format.
- Test with a small redemption after setup to ensure proper delivery before sending larger amounts.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_005.json; id: doc_credit_cards_crypto-cash_back_005 -->
## Crypto-Cash Back: Understanding Crypto Reward Conversion Rates

## How Your Rewards Convert
- You earn rewards at 2.0% on eligible purchases.
- When you redeem to crypto, a conversion fee of 1.25% applies to the amount you convert.

## Estimating Your Crypto Payout
- Net rewards converted = Your available rewards × (1 − 1.25%).
- The resulting fiat amount is then exchanged at the real-time market rate into your selected cryptocurrency.

## Practical Planning Tips
- If you anticipate price volatility, consider redeeming in smaller tranches instead of a single large conversion.
- Compare your expected net amount before and after applying the 1.25% to decide when to redeem.
- Remember that rewards accrue at 2.0% regardless of crypto market conditions; only the redemption reflects market pricing.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_006.json; id: doc_credit_cards_crypto-cash_back_006 -->
## Crypto-Cash Back: Security and Safety of Crypto Redemptions

## Key Considerations
- Purchase protection on this card is No. Factor this into your decision-making when redeeming and spending.

## Address Verification Best Practices
- Double-check the exact public address and network before confirming a redemption.
- Use saved, verified addresses whenever possible to reduce manual entry errors.
- If your wallet requires a memo/tag, include it accurately; missing or incorrect tags may lead to loss of funds.

## Platform Controls You Can Use
- Enable notifications for redemption confirmations so you can quickly detect any unexpected activity.
- Lock your card or pause redemptions if you suspect unauthorized access until you review activity.

## After You Redeem
- Monitor the transaction status in your wallet and the app for confirmations.
- Keep records of redemption details for reconciliation and potential tax reporting needs.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_007.json; id: doc_credit_cards_crypto-cash_back_007 -->
## Crypto-Cash Back: Tax Reporting for Cryptocurrency Rewards

## Document Availability
- Tax reporting documents for crypto redemptions provided: Yes.

## What You Should Do
- Download your annual statements and any provided tax forms related to crypto redemptions.
- Keep detailed records of redemption dates, amounts, and the assets received for your own reporting.

## Timing and Access
- Check the app’s Documents or Tax section after year-end for access to any available forms.
- If additional documentation is required, export your transaction history and provide it to your tax professional.

## Important Notes
- Redemption events may have tax implications depending on your jurisdiction.
- Consult a qualified tax advisor for guidance tailored to your situation.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_008.json; id: doc_credit_cards_crypto-cash_back_008 -->
## Crypto-Cash Back: Frequently Asked Questions About Crypto Rewards

## Earning and Redemption
- How much do I earn on purchases? You earn 2.0% on eligible spend.
- What is the minimum to redeem to crypto? 30 dollars.
- How many cryptocurrencies can I choose from? Up to 12.
- Is there a conversion fee when redeeming to crypto? 1.25%.

## Costs and Limits Related to Crypto Rewards
- Do I need to pay an annual fee to access the rewards program? Annual fee: $75.00 dollars.
- Does carrying a balance affect my rewards? Your APR for carried balances is 19.49%, which does not change the earn rate but may affect your overall costs.
- Do credit limits impact how much I can earn? Your available credit range is $5,000 to $110,000 dollars; higher spend capacity can influence total rewards earned.

## Other Program Considerations
- Are tax documents provided for crypto redemptions? Yes.
- What is the foreign transaction fee if I use the card abroad? 0%.
- Can I use virtual cards and still earn rewards? Yes.
- Is purchase protection included with this card? No.
- What is the minimum monthly payment? 1.5% of the outstanding balance.

## Tips
- Plan redemptions to meet the 30 threshold efficiently.
- Consider the 1.25% when timing your conversions.
- Use virtual cards (if Yes is True) to organize spending categories that drive rewards.

---

<!-- source: documents/doc_credit_cards_crypto-cash_back_009.json; id: doc_credit_cards_crypto-cash_back_009 -->
## Crypto-Cash Back: FAQ-2

## Eligibility
- What is the minimum credit score to apply for the card to earn crypto rewards? $660.

## Payments and Fees
- What happens if I pay late? A late payment fee of $32.50 dollars may apply, and late payments can affect your account standing and eligibility to redeem rewards until you are current.

## Tips
- Set up payment reminders to avoid the $32.50 fee and keep your reward redemptions on track.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_001.json; id: doc_credit_cards_diamond_elite_card_001 -->
## Diamond Elite Card: Invitation-Only Membership - How to Qualify

## Eligibility at a glance
- Membership is by invitation only (Yes).
- You should maintain a credit score of at least $780 to be considered.

## How invitations are typically extended
- Invitations are sent to clients who demonstrate exceptional creditworthiness and responsible account management.
- A history of timely payments, low credit utilization, and substantial verifiable income increases your likelihood of being invited.
- Relationship depth with Rho-Bank (deposit history, assets under management, and tenure) may be reviewed when invitations are determined.

## Strengthen your candidacy
- Keep your credit utilization well below industry norms to help support a score at or above $780.
- Avoid late or missed payments and minimize recent hard inquiries.
- Maintain steady income documentation and up-to-date contact information so you do not miss an invitation outreach.

## Important notes
- Receiving an invitation is not guaranteed even if your score is at or above $780.
- Invitations are time-limited; respond promptly if you receive one.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_002.json; id: doc_credit_cards_diamond_elite_card_002 -->
## Diamond Elite Card: Getting Started with Your Elite Account

## Activate and secure your card
1. Activate your card as instructed in your welcome kit.
2. Set a strong PIN and enable transaction alerts for purchases and cash advances.

## Understand initial terms
- Annual fee: $495.00 (billed to your first statement unless waived by an applicable promo).
- Purchase APR for carried balances: 15.99%.
- Late payment fee: $32.50.

## Review your credit line
- Your starting credit limit will fall within $37,500 to $375,000, based on a review of your profile.
- If you expect large upcoming purchases, consider requesting a proactive limit review after your first statement is generated.

## Set up payments
- Enroll in AutoPay to avoid interest on new purchases and to reduce the risk of incurring the $32.50.
- Choose statement balance or total balance to minimize interest charges at the 15.99%.

## Digital controls and virtual cards
- Virtual card management is available (Yes). Create unique numbers for merchants, set per-card limits, and freeze or delete virtual cards if needed.

## Concierge at your service
- Access elite assistance any time (Yes). Use it to coordinate reservations, trip logistics, or hard-to-book events.

## First statement checklist
- Confirm the posted $495.00 and verify any expected credits or adjustments.
- Review your credit limit and payment due date, and confirm your AutoPay setup.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_003.json; id: doc_credit_cards_diamond_elite_card_003 -->
## Diamond Elite Card: Earning 5% Cash Back on All Purchases

## How you earn
- You earn 5.0% cash back on all eligible purchases posted to your account.
- Rewards accrue when transactions post (typically within a few days of the purchase date).

## What to expect on your statement
- Each billing cycle shows your new rewards earned, prior balance, redemptions, and any adjustments for returns.
- If a purchase is returned, the associated cash back will be reversed.

## Redemption threshold
- You can redeem once your available rewards balance meets at least 5.

## Practical tips
- Use the card for everyday and large purchases to maximize the 5.0% rate.
- Keep your account in good standing to ensure rewards post without delay.

## Example calculation
- Rewards on a purchase = Purchase amount × 5.0%.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_004.json; id: doc_credit_cards_diamond_elite_card_004 -->
## Diamond Elite Card: Maximizing Your 5% Rewards on Every Transaction

## Make every eligible dollar count
- Route high-value purchases through your card to capture 5.0%.
- Consolidate recurring bills (subscriptions, utilities, insurance) on your card to steadily build rewards.

## Optimize redemption
- Track your rewards balance and redeem as soon as you meet 5 to turn earnings into statement savings.
- Schedule a monthly review so you do not leave rewards idle.

## Prevent lost rewards
- Ensure autopay or timely manual payments so your account remains in good standing and rewards post as expected.
- Avoid using the card for non-earning transactions (e.g., fees or cash equivalents) that do not generate the 5.0%.

## Monitor and adjust
- Review merchant-level spending monthly to identify opportunities to move additional eligible spend to the card.
- If a transaction posts incorrectly, contact support promptly to review the rewards accrual.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_005.json; id: doc_credit_cards_diamond_elite_card_005 -->
## Diamond Elite Card: Premium Credit Limits and Account Management

## Your credit limits
- Standard range: $37,500 to $375,000.
- Initial assignment is based on your credit profile and historical capacity to manage large lines.

## Payment expectations
- Minimum payment: 3.0% of your statement balance each cycle (or the statement minimum, if higher).
- Late payment fee: $32.50 if your payment is received after the due date.
- Interest on carried balances: 15.99%. Paying the full statement balance by the due date avoids interest on new purchases.

## Managing large purchases
- For transactions approaching your limit, consider requesting a temporary limit review in advance.
- Set real-time alerts to monitor available credit before high-value charges.

## Limit increases
- Demonstrate on-time payments and low utilization for several cycles before requesting a review.
- Provide current income documentation to support a higher limit within the $37,500–$375,000 range.

## Avoiding fees and interest
- Enroll in autopay and schedule payments a few days before the due date.
- If you must carry a balance, plan a paydown schedule to reduce exposure to the 15.99%.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_006.json; id: doc_credit_cards_diamond_elite_card_006 -->
## Diamond Elite Card: Understanding Your Annual Fee and Elite Benefits

## Annual fee
- Your standard annual fee is $495.00. It appears on your first statement and on the anniversary each year thereafter unless waived by a qualifying promotion.
- Interest on carried balances, if any, accrues at 15.99% and is separate from the annual fee.

## Invitation promo: fee waiver and credit
- If you meet the invitation spending requirement of $50,000 within the specified promo period, your annual fee is waived (Yes).
- You also receive a $5,000 statement credit after qualification.

## How the waiver and credit apply
- The $495.00 will be waived on the billing statement after you satisfy the $50,000.
- The $5,000 posts after qualification is confirmed; timing may vary by billing cycle.

## If you do not meet the requirement
- The standard $495.00 remains on your account.
- You can still avoid interest by paying your statement balance in full, even if the fee is not waived.

## Verification tips
- Track your cumulative spend toward $50,000 during the promo window and keep all receipts.
- Review the first two statements carefully to confirm the waiver and credit have posted.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_007.json; id: doc_credit_cards_diamond_elite_card_007 -->
## Diamond Elite Card: Exclusive Benefits and 24/7 Concierge Services

## Concierge access
- You have round-the-clock elite assistance (Yes). Use it to coordinate reservations, complex itineraries, and high-demand events.
- For time-sensitive requests, include preferred times, budgets, and alternates to speed fulfillment.

## International advantage
- Foreign transaction fee: 0%. Use your card abroad without added bank conversion fees.

## Purchase protection
- Covered purchase window: 150 days from the date of purchase.
- Coverage maximum: Unlimited (Yes), subject to policy terms and exclusions.
- To file a claim, retain your itemized receipt, proof of loss or damage, and any police or carrier reports (if applicable).

## Best practices
- For high-value items, photograph the item and serial number at purchase to streamline claims.
- When traveling internationally, notify concierge of your itinerary so they can assist with bookings and provide local recommendations.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_008.json; id: doc_credit_cards_diamond_elite_card_008 -->
## Diamond Elite Card: No Foreign Transaction Fees - Global Purchasing Power

## What you save
- Foreign transaction fee: 0%. Your international purchases are not subject to additional bank conversion fees.

## Using your card abroad
- Pay in local currency when offered a choice to avoid unfavorable dynamic currency conversion rates.
- Enable travel alerts so legitimate international activity is recognized.
- Keep merchant receipts until transactions post and exchange rates settle.

## Disputes and returns
- If a charge posts incorrectly after currency conversion, contact support promptly with the receipt and transaction details.
- Returns may take longer to appear internationally; monitor statements until the credit posts.

---

<!-- source: documents/doc_credit_cards_diamond_elite_card_009.json; id: doc_credit_cards_diamond_elite_card_009 -->
## Diamond Elite Card: Invitation Promo Offer - Spend and Earn Rewards

## Key promo details
- Campaign window: 2025-11-01 to 2026-01-31.
- Spending requirement: $50,000.
- Time to qualify once you are invited: 1 month(s).
- Outcome upon qualification: Annual fee waived (Yes) and a $5,000 statement credit applied.
- Standard annual fee (for reference): $495.00.

## How to qualify (step-by-step)
1. Accept your invitation during the promo window (between 2025-11-01 and 2026-01-31).
2. From the date your account opens (or the date specified in your invitation), complete eligible purchases totaling $50,000 within 1 month(s).
3. Keep your account in good standing through qualification and posting of benefits.

## Posting timeline
- Fee waiver: The $495.00 is waived on the statement following verification that you met $50,000 within 1 month(s).
- Statement credit: The $5,000 posts after qualification review; allow one billing cycle for processing.

## Tracking progress
- Monitor your cumulative eligible spend frequently to ensure you stay on pace to meet $50,000 within the allotted timeframe.
- Retain documentation for any large purchases; returns will reduce qualifying spend.

## Important notes
- Only eligible purchases count toward $50,000.
- If you do not meet the requirement within 1 month(s), the standard $495.00 applies and no $5,000 is issued.

---

<!-- source: documents/doc_credit_cards_ecocard_001.json; id: doc_credit_cards_ecocard_001 -->
## EcoCard: Apply for a Sustainable Rewards Credit Card

## Eligibility and Requirements
- Minimum credit score required to apply: 0 (0 indicates no credit score requirement).
- You must provide standard identity and income information during the application.

## How to Apply
1. Complete the online application with your personal and financial details.
2. Review the pricing and terms, including fees and interest rates listed below.
3. Submit the application and, if approved, activate your card upon receipt to begin using it.

## Credit Limits Upon Approval
- Initial credit lines are determined at approval and typically range from $5,000 to $50,000.
- Credit line increases may be reviewed over time based on account history and usage.

## Rates and Fees You Agree To
- Purchase APR on carried balances: 19.99%.
- Annual fee: $50.00.
- Foreign transaction fee (international purchases): 1.0%.
- Late payment fee (if you miss the due date): $32.50.

## New-Customer Bonus at Sign-Up
- Spend $5,000 in eligible purchases within your first month to earn $2,000 sustainability points.
- Bonus points are awarded once the threshold is met and the qualifying period closes.

## After You Apply
- You will receive a decision or a request for additional documentation.
- If approved, set up your online account and add your card to a digital wallet to start using it immediately after activation.

---

<!-- source: documents/doc_credit_cards_ecocard_002.json; id: doc_credit_cards_ecocard_002 -->
## EcoCard: How to Earn Sustainability Points on Green Purchases

## Earning Rates
- Green purchases: Earn $5.00 sustainability points per dollar spent at qualifying green merchants and categories.
- Other purchases: Earn $1.00 sustainability points per dollar.

## How to Maximize Green Earnings
- Use your card at certified green partners and eco-friendly categories (e.g., public transit, EV charging, renewable energy subscriptions) to receive the higher earn rate.
- When shopping online, check that the merchant is listed as a qualifying green merchant before checkout.

## Examples
- A $100 purchase at a qualifying green merchant earns 100 × $5.00 points.
- A $100 purchase at a non-green merchant earns 100 × $1.00 points.

## Tips to Ensure You Earn Correctly
- Keep transactions separate: If a cart mixes green and non-green items at a non-partner merchant, the entire purchase may earn at the non-green rate.
- Save receipts for any purchases you believe should qualify as green; this helps in resolving any earn-rate disputes.
- If a transaction is returned or refunded, the corresponding points will be reversed at the original earn rate.

---

<!-- source: documents/doc_credit_cards_ecocard_003.json; id: doc_credit_cards_ecocard_003 -->
## EcoCard: Which Merchants and Purchases Qualify as Green?

## What Qualifies as Green
- You earn $5.00 points per dollar on purchases that meet our green criteria, which generally include:
  - Public transportation passes and fares
  - Electric vehicle charging
  - Renewable energy subscriptions and providers
  - Certified sustainable retailers and eco-labeled products
  - Local bike share and micromobility services

## Partner Network
- We maintain a network of approximately 3 certified green merchant partners.
- Purchases at these partners are recognized automatically as green.

## Verifying Merchant Eligibility
- Look for a green badge in our merchant directory before you pay.
- On receipts and statements, eligible transactions may display a green indicator.
- If you believe a purchase should qualify, contact support with your receipt and merchant details for review.

## Common Edge Cases
- Marketplaces and delivery platforms may process payments through non-green parent entities; in those cases, the purchase may not qualify.
- Mixed carts at non-partner merchants may not qualify if the merchant cannot provide item-level green data.
- Gift cards and cash equivalents typically do not qualify as green purchases.

---

<!-- source: documents/doc_credit_cards_ecocard_004.json; id: doc_credit_cards_ecocard_004 -->
## EcoCard: Exceptions and Exclusions

## What is excluded from the higher sustainability points rate on EcoCard

The following specific merchants do NOT earn the higher sustainability points rate ($5.00 points per dollar) and instead earn the standard rate ($1.00 point per dollar):

### General Retailers (even for eco-friendly product purchases)
- Target
- Walmart
- Amazon

### Thrift and Resale Markets
- ThredUp

### Note on EV Charging
EV charging only qualifies for green rewards when using one of our 3 certified partner charging networks: Tesla Supercharger, ChargePoint, or EVgo. Charging at any other network does not qualify.

## Clarifications and tips
- EcoCard purchases at the retailers listed above earn the standard rate of $1.00 point per dollar, not the higher $5.00 points per dollar.
- The exclusion applies to all purchase channels with those merchants (in-store, online, app, pickup, and delivery).
- Buying eco-labeled or “sustainable” items from the excluded general retailers still earns the standard rate.
- For Amazon marketplace orders, transactions processed by Amazon are treated as Amazon purchases and are excluded from the higher rate.
- For EV charging, confirm the charging network on your receipt or session summary. Only sessions on Tesla Supercharger, ChargePoint, or EVgo qualify for the higher rate; all other networks do not qualify.

## Examples
- A $100 purchase at Target earns 100 × $1.00 points (not the $5.00 rate).
- An eco-friendly household item bought from Amazon earns the standard $1.00 point per dollar.
- An EV charging session on a network other than Tesla Supercharger, ChargePoint, or EVgo will not earn the higher $5.00 points per dollar.

---

<!-- source: documents/doc_credit_cards_ecocard_005.json; id: doc_credit_cards_ecocard_005 -->
## EcoCard: Redeeming Sustainability Points for Rewards

## When You Can Redeem
- You need at least $3,000 points available to initiate a redemption.

## How Value Is Calculated
- Redemptions are valued at $0.01 per point.
- Example conversions:
  - Redeeming 5,000 points yields 5,000 × $0.01 in value.
  - Redeeming 20,000 points yields 20,000 × $0.01 in value.

## Redemption Steps
1. Go to Rewards in your account and select Redeem.
2. Choose your redemption amount (at or above the minimum).
3. Review the calculated value and confirm.
4. Your redemption will process and appear on your account once completed.

## Tips for a Smooth Redemption
- Ensure you have enough posted (not pending) points.
- If you recently returned a purchase, wait for any point reversals to settle before redeeming.
- Split redemptions are allowed as long as each request meets the minimum.

---

<!-- source: documents/doc_credit_cards_ecocard_006.json; id: doc_credit_cards_ecocard_006 -->
## EcoCard: Tracking Your Environmental Impact

## Availability
- Environmental impact tracking is available: Yes.

## Reporting Frequency
- Carbon footprint reports are generated monthly.

## What You’ll See
- Estimated emissions associated with your card spend, broken down by category.
- Trends over time, including month-over-month or quarter-over-quarter changes.
- Highlights of green spending that helped reduce your overall impact.

## How to Access Your Reports
1. Navigate to the Environmental Impact section in your account dashboard.
2. Select the desired period (aligned to the monthly reporting cadence).
3. Download or share a summary for your records if needed.

## Best Practices
- Categorize transactions promptly to improve the accuracy of your footprint estimate.
- Review notable outliers and reclassify transactions if they were miscategorized.
- Use the insights to shift more spend to greener categories over time.

---

<!-- source: documents/doc_credit_cards_ecocard_007.json; id: doc_credit_cards_ecocard_007 -->
## EcoCard: Partner Merchants and Eco-Friendly Shopping Guide

## Finding Partner Merchants
- Shop confidently with our network of approximately 3 certified green merchant partners.

## How to Locate Partners
- Use the in-app merchant directory and filter for certified green partners.
- Look for the green badge on merchant profiles and at checkout pages.

## Shopping Tips
- Plan recurring eco-friendly expenses (e.g., transit passes, EV charging) with partner merchants to simplify tracking.
- When buying online, confirm the seller of record is the certified partner (not a third-party marketplace) to ensure recognition.
- Keep receipts for any purchases you believe should be recognized as eco-friendly if you need to request a review.

## Staying Up to Date
- Partner lists can evolve; check the directory before large purchases.
- If your favorite eco merchant isn’t listed, suggest it through the feedback option in the directory.

---

<!-- source: documents/doc_credit_cards_ecocard_008.json; id: doc_credit_cards_ecocard_008 -->
## EcoCard: Making Payments and Managing Your Account

## Minimum Payment and Due Date
- Your minimum monthly payment is 1.0% of your outstanding balance (plus any past due amounts and fees as applicable).
- Pay by the due date to avoid a late payment fee of $32.50.

## Interest and Fees to Monitor
- Standard APR on carried balances: 19.99%.
- Annual fee: $50.00.
- Foreign transaction fee on international purchases: 1.0%.

## Credit Limits
- Your credit line is set at approval and typically falls between $5,000 and $50,000.

## Set Up and Manage Payments
1. Add a funding account for payments.
2. Enroll in autopay to pay the statement balance, minimum due, or a fixed amount each month.
3. Schedule one-time payments for additional flexibility.
4. Confirm payment posting to ensure your balance and available credit update.

## Avoiding Fees and Interest
- Enable payment reminders a few days before the due date.
- Consider paying more than the minimum to reduce interest accrual at 19.99%.

## Virtual Card Management
- Virtual card management features are available: Yes.
- Create, lock, or delete virtual card numbers to control subscriptions and online purchases.

## Account Hygiene
- Review statements monthly for accuracy.
- Update contact details to receive timely alerts and confirmations.

---

<!-- source: documents/doc_credit_cards_ecocard_009.json; id: doc_credit_cards_ecocard_009 -->
## EcoCard: New Customer Promo - Earn Bonus Sustainability Points

## Offer Window
- This promotion runs from 2025-08-01 through 2025-12-15.

## How to Qualify
- Spend at least $5,000 in eligible purchases within your first 1 month of account opening.
- You must be a new customer and the account must be open and in good standing when the bonus is awarded.

## Bonus Amount
- Earn $2,000 sustainability points once you meet the spending threshold within the qualifying period.

## Posting Timeline
- Bonus points typically post after the qualifying period closes and your transactions have cleared.

## Exclusions and Tips
- Returns, chargebacks, and disputed transactions reduce your qualifying spend.
- Balance transfers, cash equivalents, and fees do not count toward the threshold.
- Track your progress in the Rewards section to ensure you meet the $5,000 requirement on time.

---

<!-- source: documents/doc_credit_cards_ecocard_010.json; id: doc_credit_cards_ecocard_010 -->
## EcoCard: New Customer Promo - 0% APR for the First Year

## Promo Period
- Accounts opened during 2024-10-01 through 2025-03-31 are eligible.

## Promotional APR
- Enjoy a promotional APR of 0% on carried balances for the first 12 billing cycles from account opening.

## After the Promo Ends
- At the end of the 12-month promotional period, any remaining balance and new carried balances accrue interest at your standard rate of 19.99%.

## How to Make the Most of the Offer
- Set reminders for when your 12th billing cycle approaches so you can plan payoff strategies before the rate reverts to 19.99%.
- Consider larger early payments to reduce your balance during the 0% period.

## Important Notes
- You must keep your account open and in good standing to maintain eligibility for the promotional rate.
- The promotional rate applies from the date of account opening and lasts for 12 billing cycles.

---

<!-- source: documents/doc_credit_cards_ecocard_011.json; id: doc_credit_cards_ecocard_011 -->
## EcoCard: Referral Program - Earn Rewards for Referring Friends

## What You Earn
- Receive 50 for each successful referral
- You can earn up to 7 referral bonuses per calendar year

## What Your Referral Must Do
- The referred person must be approved and spend at least $500 within 60 days of account opening

## How to Refer
1. Share your referral link or code with friends and family
2. Ensure they apply using your link or code so the referral is tracked
3. You'll be notified when the referral meets the qualifying spend requirement

## Payout Timing
- Your bonus typically posts within one to two billing cycles after the referred account meets the $500 requirement

## Program Tips
- Remind your referral to activate their card promptly and add recurring bills to help them meet $500 within 60 days
- Track your annual count to stay within the 7 limit

---

<!-- source: documents/doc_credit_cards_gold_rewards_card_001.json; id: doc_credit_cards_gold_rewards_card_001 -->
## Gold Rewards Card: Apply for a Premium Credit Card

## Eligibility and Key Terms
- Minimum credit score required: $720
- Rho‑Bank+ premium subscription required: Yes
- Annual fee: $0.00
- Cash back on all purchases: 2.5%
- APR on carried balances: 17.99%
- Foreign transaction fee: 0%
- Late payment fee: $32.50
- Minimum rewards needed to redeem: $15
- Purchase protection: 105 days from purchase, up to $7,500 per covered claim
- Virtual card management available: Yes

## Credit Limits
Approved credit limits typically range from $17,500 to $112,500. Your initial limit is determined during underwriting based on your credit profile and supplied financial information.

## How to Apply
1. Confirm you have an active Rho‑Bank+ subscription (required: Yes).
2. Prepare documentation typically requested during credit evaluation (e.g., government ID, income details, and address verification).
3. Complete the application in your Rho‑Bank dashboard and consent to a credit pull (minimum score: $720).
4. Review key terms before submission:
   - APR range on carried balances: 17.99%
   - Annual fee: $0.00
   - Late payment fee: $32.50
   - Rewards redemption minimum: $15
   - Purchase protection period and cap: 105 days; $7,500 per claim
   - Foreign transaction fee: 0%
5. Submit and monitor your application status. If additional information is needed, you will receive a prompt to upload or confirm details.
6. Upon approval, your initial limit will be set within $17,500–$112,500.

## After Approval
- If enabled on your account, you can create and manage virtual cards immediately: Yes.
- Purchases made after activation begin earning cash back at 2.5% and are covered by purchase protection for 105 days up to $7,500 per claim.

---

<!-- source: documents/doc_credit_cards_gold_rewards_card_002.json; id: doc_credit_cards_gold_rewards_card_002 -->
## Gold Rewards Card: Concierge Support Services - What's Included

## Availability and Response
- 24/7 access to the concierge team: Yes
- Maximum response time for new requests: within 2 hours

## What You Can Ask the Concierge To Handle
- Travel assistance: itinerary planning, flight and hotel research, last‑minute booking coordination
- Dining and entertainment: reservations, wait‑list monitoring, event ticket research
- Personal logistics: gift sourcing, courier coordination, appointment scheduling
- Trip disruption support: rebooking guidance and vendor coordination when plans change
- Research and recommendations: vetted shortlists tailored to your preferences

## How Requests Are Managed
- Your concierge will confirm the request scope, timing, and any budget constraints.
- You will receive curated options with pricing and availability details.
- Once you approve an option, the concierge proceeds with booking or introductions as appropriate.

## Costs and Authorizations
- The concierge service itself is included; third‑party costs (e.g., tickets, bookings, deliveries) are your responsibility.
- The team will not finalize any purchase without your explicit approval and payment authorization.

## Practical Limits
- Availability of reservations, tickets, and vendor services cannot be guaranteed and may vary by region and season.
- Response times may be impacted by vendor hours, but initial acknowledgment will occur within 2 hours.

---

<!-- source: documents/doc_credit_cards_gold_rewards_card_003.json; id: doc_credit_cards_gold_rewards_card_003 -->
## Gold Rewards Card: How to Contact Your Dedicated Concierge

## Contact Channels
- In‑app chat: Start a new Concierge thread from your card dashboard for the fastest routing.
- Email: Send your request details and any deadlines; you will receive confirmation and a case reference.
- Phone: Call the concierge line for time‑sensitive needs; follow the prompts to reach a live specialist.

## What to Include in Your Request
- Desired outcome (e.g., reservation for two, budget range, preferred dates/times)
- Location or venue preferences and any alternatives
- Deadlines or decision points (e.g., must book by a specific time)
- Approval parameters (e.g., maximum price, cancellation terms you’ll accept)

## Availability and Acknowledgment
- The concierge team is available around the clock: Yes
- You will receive an initial acknowledgment within 2 hours, followed by curated options or clarifying questions.

## Escalations and Updates
- Reply in the same chat or email thread to keep context intact.
- If your timeline changes, note the new deadline so the team can reprioritize.
- For urgent updates, call to flag the request after sending a brief summary in writing.

---

<!-- source: documents/doc_credit_cards_gold_rewards_card_004.json; id: doc_credit_cards_gold_rewards_card_004 -->
## Gold Rewards Card: No Foreign Transaction Fees - International Purchases Made Easy

## Your Fee on International Purchases
- Foreign transaction fee charged by Rho‑Bank on this card: 0%

## What Counts as an International Purchase
- In‑person transactions at merchants outside your home country
- Online purchases processed by a merchant whose acquiring bank or payment gateway is located abroad
- Subscriptions billed by international entities, even if priced in your home currency

## Currency Conversion Considerations
- Some merchants may offer dynamic currency conversion at checkout. Choosing local currency can yield better rates, but you should compare the total before confirming.
- Network exchange rates and any merchant‑applied conversion charges are separate from Rho‑Bank’s foreign transaction fee of 0%.

## Tips for Smooth International Use
- Enable travel notifications if your risk controls require it.
- Keep a backup payment method for locations with connectivity or network constraints.
- Retain receipts for any disputed charges and contact support promptly with details.

---

<!-- source: documents/doc_credit_cards_gold_rewards_card_005.json; id: doc_credit_cards_gold_rewards_card_005 -->
## Gold Rewards Card: Managing Your Account and Payment Options

## Making Payments
- Minimum payment due each cycle: 2.0% of your outstanding balance (or your full balance if lower than that threshold), plus any past‑due amounts.
- Payment methods: set up autopay, schedule one‑time ACH payments, or submit manual payments on or before the due date.
- Late payments may incur a fee of $32.50. Paying at least the minimum by the due date helps you avoid this charge.

## Rates and Fees in Your Account
- APR on carried balances: 17.99%
- Annual fee: $0.00

## Rewards Management
- Earn 2.5% cash back on all purchases.
- You can redeem once your available rewards meet the minimum of $15.

## Purchase Protection
- Eligible items are covered for 105 days from the transaction date.
- Maximum coverage per protection claim: $7,500. Retain your receipts and relevant documentation to expedite claims.

## Credit Limits
- Your available credit is set during approval and may be adjusted upon review.
- Typical range for approved limits: $17,500 to $112,500.
- To request a credit limit increase, ensure recent on‑time payments and provide updated income information for review.

## Managing Due Dates and Autopay
- You can change your payment due date to better align with cash flow, subject to eligibility.
- Autopay options include minimum due, statement balance, or a fixed custom amount. Verify your bank account details before the first scheduled draft.

## Keeping Your Account in Good Standing
- Pay at least 2.0% by the due date to avoid late fees and help protect your account status.
- Monitor your statements for accuracy and redeem rewards once you reach $15.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_001.json; id: doc_credit_cards_platinum_rewards_card_001 -->
## Platinum Rewards Card: Getting Started with Your Platinum Account

## Activate and Set Up
- Activate your card as soon as it arrives, then add it to your digital wallet for immediate use.
- Set up account alerts for transactions, payments, and unusual activity.

## Understand Your Rates and Limits
- Your purchase APR is 16.99% (variable). Review it in your account details before your first transaction.
- Typical approved credit limits range from $25,000 to $150,000. Your exact limit appears in your approval details.

## Payments and Autopay
- Choose an autopay option (minimum due, statement balance, or custom amount) to avoid interest and fees.
- The minimum monthly payment is 2.5% of your outstanding balance.
- A late payment triggers a fee of $32.50. Set due-date reminders to stay on track.

## Fees to Know on Day One
- Annual fee: $200.00.
- Foreign transaction fee: 0% on international purchases.

## Virtual Cards
- Free virtual cards are included: Yes. Use them to protect your primary card number for online purchases.
- Virtual card management is available in your account: Yes. Create, pause, or delete virtual card numbers as needed.

## First Purchases Checklist
- Confirm your billing address and contact details are current.
- Enroll in alerts and autopay.
- Add your card to frequently used merchants and services.
- Use virtual cards for new online merchants to reduce exposure.

## If You Are Still Applying
- Minimum credit score required: $750.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_002.json; id: doc_credit_cards_platinum_rewards_card_002 -->
## Platinum Rewards Card: Earning 10% Cash Back

## How You Earn
- You earn 10.0% cash back on all eligible purchases.
- Returns or credits reduce previously earned rewards on a per-transaction basis.

## Eligible and Ineligible Transactions
- Eligible: point-of-sale and online purchases posted to your account.
- Not eligible: cash advances, balance transfers, fees, interest, and other cash-equivalent transactions.

## Posting Timeline
- Rewards accrue when transactions post to your account and typically become available after the purchase posts and clears any return window.

## Redeeming Your Rewards
- You can redeem once your available rewards balance reaches at least $15.
- Common redemption options include statement credits or other available channels in your account dashboard.

## Tips to Maximize Earnings
- Use the card for everyday spend to capture 10.0% on all categories.
- Set the card as your default payment at frequently used merchants.
- Consider your net rewards after the $200.00 annual fee when planning large purchases.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_003.json; id: doc_credit_cards_platinum_rewards_card_003 -->
## Platinum Rewards Card: Enhanced Fraud Protection Features Explained

## What Is Included
- Enhanced fraud protection status: Yes.
- Real-time monitoring flags unusual transactions and prompts verification when needed.
- Quick fraud-alert handling with a target response within 17 minutes.

## Purchase Protection Window
- Items you buy are protected for 135 days from the purchase date, subject to coverage terms and exclusions. Keep receipts and order confirmations for claims.

## How Alerts and Verification Work
- When a transaction appears risky, you may receive an alert asking you to confirm or deny the charge.
- If you deny it, the transaction is declined and your card can be immediately secured while we investigate.

## Card Controls
- Temporarily lock your card if it is misplaced and unlock when found.
- Replace your card number quickly if compromise is suspected.

## Best Practices
- Enable transaction and international use alerts.
- Keep your contact details current so you receive time-sensitive prompts within the 17-minute response window.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_004.json; id: doc_credit_cards_platinum_rewards_card_004 -->
## Platinum Rewards Card: What to Do If You Suspect Fraudulent Activity

## Take Immediate Action
1. Lock your card in the app to block new charges.
2. Review recent transactions and note anything unfamiliar.
3. Report the suspected fraud through the app or support channels. Enhanced protection is active: Yes.

## What Happens Next
- We aim to review fraud alerts promptly, with responses targeted within 17 minutes.
- If unauthorized activity is confirmed, we will replace your card number and assist with disputes for impacted transactions.

## Prepare Helpful Details
- Identify the date, amount, and merchant of any suspicious charges.
- Indicate whether your card was in your possession at the time.
- Provide any travel plans or unusual purchase patterns that may be relevant.

## Aftercare
- Monitor your account closely for additional alerts.
- Update any merchants or subscriptions with your new card details if your number is changed.
- Re-enable your card only when you are confident it is secure.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_005.json; id: doc_credit_cards_platinum_rewards_card_005 -->
## Platinum Rewards Card: Free Virtual Cards - How to Create and Manage

## Availability
- Free virtual cards are included with your account: Yes.
- You can keep up to 30 active virtual cards at the same time.

## Create a Virtual Card
1. Open the virtual cards section in your account.
2. Select Create new virtual card.
3. Set optional controls such as nickname, spending limit, and merchant lock.
4. Save and copy the virtual card number, expiry, and security code for use at checkout.

## Manage Existing Virtual Cards
- Pause or unpause to temporarily stop transactions without deleting the card.
- Edit nickname and limits to match the merchant or subscription.
- Delete and replace cards when a merchant is no longer needed or if you suspect compromise.

## Best Practices
- Use a distinct virtual card per merchant or subscription for easier tracking and quick cancellation.
- Set conservative limits for new or unfamiliar merchants.
- Rotate or delete virtual cards used for one-time purchases.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_006.json; id: doc_credit_cards_platinum_rewards_card_006 -->
## Platinum Rewards Card: Using Virtual Cards for Online Shopping and Subscriptions

## When to Use Virtual Cards
- Online checkouts with unfamiliar merchants to reduce exposure of your primary card number.
- Recurring subscriptions so you can pause or delete a specific merchant without affecting other services.
- One-time purchases where you prefer a card number you can retire after use.

## Capacity and Access
- Virtual cards are included with your membership: Yes.
- Maintain up to 30 active virtual cards at once to organize spend by merchant or purpose.

## Practical Tips
- Assign clear nicknames to match the website or app where the card is used.
- Set per-card limits aligned to expected monthly subscription amounts.
- If a merchant is compromised, delete that virtual card and create a new one without replacing your physical card.

## Cost
- There is no additional fee for using virtual cards beyond the standard annual fee of $200.00.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_007.json; id: doc_credit_cards_platinum_rewards_card_007 -->
## Platinum Rewards Card: Maximizing Your Premium Benefits and Rewards

## Everyday Earning
- Use the card for daily purchases to earn 10.0% on all categories without rotating caps.

## International Spending
- Take advantage of 0% foreign transaction fees when traveling or purchasing from foreign merchants.

## Annual Fee Rebate Strategy
- Earn a $150.00 rebate on your annual fee by meeting a monthly spend threshold of $7500.00.
- Automate large, predictable expenses on the card to help consistently meet the threshold.

## Smart Redemption
- Redeem rewards once your balance reaches at least $15 to keep value working for you.

## Purchase Protection Use
- For eligible items, keep receipts and documentation to leverage purchase protection for up to 135 days after purchase.
- The maximum coverage per claim is $17,500, subject to policy terms and exclusions.

## Putting It Together
- Channel recurring bills, travel, and major purchases through the card to earn at the flat rate, avoid foreign fees, and meet the monthly threshold for the annual fee rebate.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_008.json; id: doc_credit_cards_platinum_rewards_card_008 -->
## Platinum Rewards Card: Referral Program - Earn Rewards for Referring Friends

## How It Works
- Share your referral through your account to invite friends to apply.
- For each friend who is approved and meets the qualifying spend, you earn a referral bonus of $100.

## Qualifying Spend Requirement
- The referred friend must spend at least $1,500 within 90 days of account opening to qualify you for the bonus.

## Annual Limits
- You can earn up to 7 referral bonuses per calendar year.

## Steps to Refer
1. Open the referrals section in your account.
2. Send your referral using the available sharing options.
3. Track the status of pending referrals in your dashboard.

## Payout Timing and Eligibility
- Bonuses are typically credited after the referred applicant is approved and meets the $1,500 spend requirement within 90 days.
- Self-referrals or duplicate applications do not qualify.

## Tips
- Share with friends who are likely to benefit from the card's features.
- Remind your referral to meet the $1,500 spend threshold within 90 days.
- Ensure your account is in good standing to receive bonuses promptly.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_009.json; id: doc_credit_cards_platinum_rewards_card_009 -->
## Platinum Rewards Card: New Customer Promo - First Year Annual Fee Waived

## Offer Summary
- Apply during the promo window and, if approved, your first year annual fee is $0.00 instead of $200.00.

## Promo Window
- Start date: 2024-06-01
- End date: 2024-12-31

## How to Qualify
- Submit your application within the promo window and be approved.
- The waiver applies to the first 12 months from account opening; after the first anniversary, the standard $200.00 annual fee applies.

## What to Expect on Statements
- Your first statement should show no annual fee charge for the first year.
- If you see an annual fee during the promo period in error, contact support for correction.

## Important Notes
- The waiver cannot be retroactively applied to accounts opened outside the promo window.
- Closing and reopening an account does not guarantee eligibility; new approval during the promo window is required.

---

<!-- source: documents/doc_credit_cards_platinum_rewards_card_010.json; id: doc_credit_cards_platinum_rewards_card_010 -->
## Platinum Rewards Card: Rebate Eligibility and Calcluation

## Eligibility for the Annual Fee Rebate

- The Platinum Rewards Card annual fee rebate is earned only if you meet the required monthly spending threshold in every month of your cardmember year.
- A single month below the threshold disqualifies you from receiving the rebate for that entire cardmember year; there is no partial or prorated rebate.
- If your first cardmember year’s annual fee is waived under a promotional offer, the rebate does not apply to that year. Eligibility begins with the next cardmember year in which the annual fee is billed.

## How the Monthly Calculation Window Works

- Start date: Your first monthly window begins on your account opening date.
- Refresh cadence: Each new monthly window begins on the same calendar day each month (the monthly anniversary of your account opening) and ends the day before the next monthly anniversary.
- Cardmember year: Your rebate evaluation covers 12 consecutive monthly windows, starting from your account opening date (or from the start of the first fee-billed cardmember year after any promotional waiver).
- Posting date rule: Only transactions that post within a given monthly window count toward that month’s threshold. Authorization dates do not control eligibility.

### Example timeline (no amounts)
- Account opened on the 15th:
  - Month 1 window: 15th to the 14th (inclusive by posting date)
  - Month 2 window: 15th to the 14th
  - …
  - Month 12 window: 15th to the 14th
- You must meet the monthly threshold in all 12 windows to earn the rebate for that cardmember year.

## What Counts Toward the Monthly Threshold

Included
- Net purchases posted to your Platinum Rewards Card, including purchases made by authorized users.
- Purchases made using virtual card numbers associated with your account (counted the same as your physical card).
- International purchases, provided they post as purchases.

Excluded
- Fees, interest charges, and adjustments.
- Cash advances and cash-equivalent transactions (for example, money orders, traveler’s checks, and similar cash-like activity).
- Balance transfers.
- Person-to-person money transfers and funding transactions that are coded as cash equivalents.
- Disputed transactions while unresolved.

Adjustments
- Returns, refunds, or credits reduce the monthly total in the window in which the credit posts. A return that posts in a later month can cause you to miss the threshold for that later month.
- Merchant delays can affect posting dates; only posted transactions inside the window count.

## Evaluation and Rebate Posting

- Eligibility is assessed after the close of your 12th monthly window in the cardmember year.
- If you qualified, the rebate is applied as a statement credit to your Platinum Rewards Card account after the annual fee for that cardmember year is billed.
- If the account is closed or product-changed before the year-end evaluation or rebate posting, the rebate will not be awarded.

## Practical Tips

- Track posted transactions by your monthly anniversary dates, not by statement cycle or calendar month.
- Leave a buffer above the monthly threshold to account for late postings or potential returns.
- Confirm that authorized user and virtual card purchases have posted before the monthly window closes.

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_001.json; id: doc_credit_cards_silver_rewards_card_001 -->
## Silver Rewards Card: Getting Started and Eligibility Requirements

## Eligibility Requirements
- Minimum credit score: $680
- Annual fee: $0.00
- Standard APR for carried balances after any promotional period: 18.99%
- Introductory APR for new customers (first year): 0%

### International Usage
- Foreign transaction fee without a premium subscription: 2.75%
- Foreign transaction fee with a premium subscription: 0%

## Credit Limits
- Initial credit limits typically range from $10,000 to $100,000, subject to approval

## Included Protections (At a Glance)
- Purchase protection: eligible items are protected for 90 days after purchase, up to $3,000 per claim

## Rewards Basics When You Get Started
- Purchases outside top categories earn 1.0% back

## Virtual Card Availability
- Virtual card management features are No for this card

## How to Apply
1. Complete the online application with your personal information and income details
2. Consent to a credit check and submit any requested documentation
3. Review your preliminary credit limit offer and terms
4. Accept the terms to finalize your account setup

## After Approval
- Activate your physical card upon arrival and add it to your preferred digital wallets
- Set up account alerts and autopay to avoid missed payments
- Review your benefits summary, including purchase protection and international fee terms noted above

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_002.json; id: doc_credit_cards_silver_rewards_card_002 -->
## Silver Rewards Card: How to Earn 4% Cash Back on Travel and Software Purchases

## Earning at the Enhanced Rate
- Pay with your card for eligible travel and software transactions to earn 4.0% back

## Steps to Ensure You Earn Properly
1. Use your card directly with the merchant; third-party wallets and processors may alter merchant classification
2. Check that the merchant is categorized in a travel or software/SaaS merchant category; rewards are based on the merchant’s submitted category
3. Allow transactions to post; rewards are calculated after posting, not at authorization
4. Keep receipts and invoices; if a purchase is misclassified, you may be asked to provide documentation during a rewards review

## Transactions That Typically Do Not Qualify
- Gift cards, person-to-person payments, fees, interest, and insurance premiums charged by the bank
- Returned or refunded purchases (rewards are reversed when credits post)

## Visibility of Rewards
- You will see pending earnings soon after posting; final amounts may adjust if the merchant updates the transaction or issues a credit

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_003.json; id: doc_credit_cards_silver_rewards_card_003 -->
## Silver Rewards Card: Which Travel Purchases Qualify for 4% Cash Back?

## Travel Purchases That Typically Qualify
You earn 4.0% back when the transaction is categorized as travel. Examples include:
- Airlines and airfare booked directly with carriers
- Hotels, resorts, and motels
- Car rentals and car-sharing agencies
- Passenger rail (intercity trains), ferries, and long-distance bus operators
- Online travel agencies and tour operators when they are the merchant of record
- Rideshare and taxis when processed under a travel category

## Situations That May Not Qualify
- In-flight or onboard purchases coded as retail or food rather than travel
- Vacation rentals or home-sharing platforms coded under real estate or “miscellaneous” categories
- Parking garages, tolls, or local transit if the merchant is not classified as travel
- Purchases made through third-party payment processors that mask the travel category

## Tips to Ensure Eligibility
- Book directly with travel providers or well-known travel agencies that act as merchant of record
- Review your statement after posting; if an eligible trip did not earn at the travel rate, contact support with receipts for a category review

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_004.json; id: doc_credit_cards_silver_rewards_card_004 -->
## Silver Rewards Card: Software and SaaS Spending - Qualifying Categories

## What Counts as Software/SaaS
Transactions must be categorized by the merchant as software or SaaS to earn 4.0% back. Examples include:
- Subscription-based productivity suites, collaboration tools, and project management platforms
- Cloud services, developer tools, version control, CI/CD platforms, and code hosting
- Cybersecurity subscriptions, endpoint protection, and identity management
- Design, analytics, CRM, ERP, and accounting software subscriptions

## Purchases That May Not Qualify
- Hardware devices, peripherals, or equipment sold by tech retailers
- Telecommunications, internet service providers, or hosting billed under telecom categories
- App store gift cards and prepaid stored-value products

## Tips to Ensure Proper Category
- Purchase directly from the software provider’s billing portal or official sales channel
- Keep invoices showing the subscription description; if the transaction is miscategorized, you may request a category review
- Avoid paying through third-party processors that may categorize the charge as generic services

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_005.json; id: doc_credit_cards_silver_rewards_card_005 -->
## Silver Rewards Card: Understanding Your Included Travel Insurance Coverage

## Coverage Overview
- Per-trip coverage limit: up to $15,000
- Covered incident types: up to 5 categories (for example, trip cancellation or interruption, delays, lost or delayed baggage, or similar covered events)

## Key Eligibility Conditions
- Charge the covered travel fare in full to your card for coverage to apply
- Coverage applies per trip and is subject to policy terms, exclusions, and documentation requirements

## What Is Typically Covered
- Non-refundable, prepaid travel expenses when a covered event occurs
- Essential items during eligible baggage delay
- Reasonable additional costs due to covered delays

## What Is Typically Not Covered
- Known events or foreseen issues at the time of booking
- Non-covered reasons for cancellation or changes
- Losses without required documentation (e.g., carrier delay notices, receipts)

## How Benefits Are Applied
- Reimbursements are capped per trip at $15,000 and depend on the specific covered incident type among the up to 5 categories
- Benefits may be secondary to other applicable coverage you hold

## Proof You Should Keep
- Original itineraries and tickets
- Receipts for additional expenses
- Official delay/cancellation notices or property irregularity reports (for baggage issues)

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_006.json; id: doc_credit_cards_silver_rewards_card_006 -->
## Silver Rewards Card: How to File a Travel Insurance Claim

## Before You Start
- Confirm your trip was charged to your card; this is required for coverage
- Review your policy documents to verify your incident is one of the up to 5 covered categories

## Step-by-Step Claim Process
1. Notify the carrier or service provider immediately and obtain written confirmation of the incident (e.g., delay notice)
2. Collect documentation: itineraries, receipts, proof of payment, and any relevant reports
3. Submit your claim through the insurer’s designated portal or the channel provided in your policy documents
4. Upload all supporting evidence and complete required forms
5. Respond promptly to any requests for additional information

## Claim Amounts and Limits
- Reimbursement is subject to a per-trip cap of $15,000
- Individual expense categories may have sub-limits and waiting periods as specified in the policy

## Tips for a Faster Decision
- Ensure names and dates match across tickets, receipts, and statements
- Provide carrier confirmations for delays/cancellations and baggage claims for lost/delayed luggage
- Submit your claim as soon as practical after the incident

## After Submission
- You will receive confirmation and a claim reference number
- Approved claims are paid up to $15,000, less any applicable sub-limits or exclusions stated in the policy

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_007.json; id: doc_credit_cards_silver_rewards_card_007 -->
## Silver Rewards Card: Making Payments and Managing Your Account

## Monthly Payments
- Your minimum payment is 1.5% of your statement balance (subject to a minimum dollar amount as shown on your statement)
- A late payment may incur a fee of $32.50

## Interest on Carried Balances
- The standard APR for balances you carry is 18.99%
- There is no annual fee: $0.00

## Credit Limits
- Approved limits generally fall between $10,000 and $100,000 based on credit profile and underwriting

## International Purchases
- Foreign transaction fee without a premium subscription: 2.75%
- Foreign transaction fee with a premium subscription: 0%

## Rewards Redemption
- You can redeem rewards once you have at least 17 available

## Purchase Protection Reminders
- Eligible items are protected for 90 days after purchase
- Maximum coverage per claim: $3,000

## Best Practices
- Set up autopay to cover at least the minimum due and avoid $32.50
- Pay your statement in full to avoid interest at 18.99%
- Monitor utilization relative to your limit (between $10,000 and $100,000) to maintain flexibility
- When traveling, consider subscription options that affect the foreign transaction fee shown above

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_008.json; id: doc_credit_cards_silver_rewards_card_008 -->
## Silver Rewards Card: Maximizing Rewards on Business Travel and Tech Expenses

## Booking and Subscription Tactics
- Route air, lodging, and transportation charges through your card to accelerate earnings in top travel categories
- Put recurring software and SaaS subscriptions on autopay with your card to ensure consistent category rewards

## International Strategy
- If you maintain the premium subscription, international purchases incur 0% in foreign transaction fees, which helps preserve your rewards when traveling abroad

## Don’t Overlook Everyday Spend
- Use your card for non-category purchases to earn at least 1.0% back, then consolidate redemptions once you reach 17

## Redemption Timing
- Plan redemptions around billing cycles so new earnings post and you meet the 17 in a single statement period

## Administrative Tips
- Keep vendor lists current; when switching software providers, update your card on file so you continue to capture rewards without interruption
- Review posted transactions to confirm category alignment; request a review if a known travel or software purchase appears misclassified

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_009.json; id: doc_credit_cards_silver_rewards_card_009 -->
## Silver Rewards Card: New Customer Promo - 0% APR for the First Year

## Promotional Rate Details
- Introductory APR on carried balances for new customers: 0%
- Standard APR after the promotional period ends: 18.99%

## Offer Window
- Applications and account openings must occur within: 2025-10-15 to 2025-12-31

## How It Works
1. Open a new account within the offer window
2. For the first year from account opening, balances you carry are charged 0%
3. After the first year, your APR reverts to 18.99%

## Important Considerations
- Pay at least the statement minimum each month to keep your account in good standing throughout the promo period
- Plan larger purchases early in your first year to maximize the time at 0%
- When the promo ends, any remaining balance begins to accrue interest at 18.99%

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_010.json; id: doc_credit_cards_silver_rewards_card_010 -->
## Silver Rewards Card: New Customer Promo - $500 Statement Credit Signup Bonus

## Bonus Amount and Requirement
- Earn a statement credit of $500 when you spend $2,000 in the first 1 month(s) after account opening

## Offer Window
- Accounts must be opened within: 2025-01-01 to 2025-06-30

## How to Qualify
1. Open a new account during the offer window
2. Make qualifying purchases that post to your account totaling $2,000 within 1 month(s) from account opening
3. Keep your account open and in good standing through the bonus fulfillment date

## What Counts Toward the Threshold
- Net purchases (purchases minus returns/credits) that post within the qualifying period

## When You’ll Receive the Credit
- The $500 typically posts within two billing cycles after you meet the spending requirement

## Tips
- Set recurring bills and subscriptions on your card immediately after approval to reach $2,000 within 1 month(s)
- Track posted transactions (not just authorizations) to confirm progress toward the threshold

---

<!-- source: documents/doc_credit_cards_silver_rewards_card_011.json; id: doc_credit_cards_silver_rewards_card_011 -->
## Silver Rewards Card: Referral Program - Earn Rewards for Referring Friends

## What You Earn
- Receive 75 for each successful referral
- You can earn up to 7 referral bonuses per calendar year

## What Your Referral Must Do
- The referred person must be approved and spend at least $750 within 60 days of account opening

## How to Refer
1. Share your referral link or code with friends and colleagues
2. Ensure they apply using your link or code so the referral is tracked
3. You’ll be notified when the referral meets the qualifying spend requirement

## Payout Timing
- Your bonus typically posts within one to two billing cycles after the referred account meets the $750 requirement

## Program Tips
- Remind your referral to activate their card promptly and add recurring bills to help them meet $750 within 60 days
- Track your annual count to stay within the 7 limit

---

<!-- source: documents/doc_credit_cards_virtual_card_management_001.json; id: doc_credit_cards_virtual_card_management_001 -->
## Virtual Card Management: Getting Started with Virtual Cards

## Quick setup checklist
- Confirm instant issuance availability: Yes
- Expected issuance time: 5 seconds
- Maximum active virtual cards per account: 60
- Support for recurring-use cards: Yes
- Annual fee for this feature: $25.00

## Create your first virtual card
1. Go to Cards in your dashboard and select Virtual.
2. Choose Create new card.
3. Select the intended usage profile. If you need a card that can be reused for ongoing payments, choose the recurring option (availability: Yes).
4. Review and confirm. Your card details will be issued in 5 seconds if instant issuance is enabled (Yes).
5. Securely copy the card details only where needed.

## Capacity and costs
- You can keep up to 60 active virtual cards per account. Archive or cancel cards you no longer need before creating new ones if you hit this limit.
- The annual fee for virtual card management is $25.00. Plan issuance volume and usage to align with your cost expectations.

## Timing expectations
- If instant issuance is enabled (Yes), newly created virtual cards appear within 5 seconds.
- Leave the creation screen open until the card number and security details display.

### Recurring-use cards
- When enabled (Yes), select the recurring option at creation to support repeated transactions with the same vendor.

## Troubleshooting your first issuance
- If the card is not visible after 5 seconds, refresh the card list and verify that instant issuance is enabled (Yes).
- If you are approaching the maximum of 60 active cards, archive or cancel unused cards and retry.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_002.json; id: doc_credit_cards_virtual_card_management_002 -->
## Virtual Card Management: How to Instantly Issue a Virtual Card

## Prerequisites
- Instant issuance must be enabled: Yes

## Steps to issue instantly
1. Navigate to Cards > Virtual.
2. Select Create new card.
3. Complete the required fields and confirm.
4. Wait for the card details to appear. With instant issuance (Yes), this takes about 5 seconds.

## Timing and verification
- Typical issuance time: 5 seconds from submission.
- Confirm that the card number, expiry, and security code are visible before leaving the screen.

## Common issues
- If the card does not display after 5 seconds, refresh the card list.
- Verify that instant issuance is enabled (Yes). Re-submit the request if needed.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_003.json; id: doc_credit_cards_virtual_card_management_003 -->
## Virtual Card Management: Revoking and Canceling Virtual Cards

## Choose the right action
- Revoke to immediately disable a card and block new authorizations.
- Cancel to permanently close a card you no longer intend to use.

## Revoke a virtual card
1. Open Cards > Virtual and select the target card.
2. Choose Revoke.
3. Confirm the action. Revocation is instant (Yes) and takes effect within 3 seconds.
4. Verify that new payment attempts are declined.

## Cancel a virtual card
1. Open the card details.
2. Select Cancel card and confirm.
3. The cancellation completes within 3 seconds. Ensure the card is removed from any saved payment profiles.

## Post-action checks
- Attempting a small authorization should decline within 3 seconds after revoke/cancel.
- Update internal records to reflect the status change.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_004.json; id: doc_credit_cards_virtual_card_management_004 -->
## Virtual Card Management: Setting Up Team Spending Caps and Limits

## Enable spending controls
- Verify that team spending caps are available: Yes

## Set a per-card spending limit
1. Go to Cards > Virtual and open the target card.
2. Select Set limit.
3. Enter an amount between $55 and $30,000.
4. Choose the reset period (for example, per transaction, daily, or monthly) and save.

## Apply team-wide caps
1. Navigate to Team settings > Spending controls.
2. If supported (Yes), add a cap that applies across selected team members or card groups.
3. Define the cap amount and reset period, then save.

## Restrict merchant categories
- If available (Yes), select allowed or blocked merchant categories for a card or team policy to prevent out-of-policy spend.

## Review and adjust
- Start with conservative per-card limits (near $55) and increase as needed.
- Periodically compare limits against actual spend and adjust within the allowed range up to $30,000.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_005.json; id: doc_credit_cards_virtual_card_management_005 -->
## Virtual Card Management: Creating One-Time Use Cards for Security

## Availability
- One-time (single-use) virtual cards must be enabled: Yes

## Create a one-time use card
1. Go to Cards > Virtual and select Create new card.
2. Choose the one-time use option (availability: Yes).
3. Confirm and generate the card details.
4. Use the card for a single transaction and do not store it for future use.

## Usage notes
- After one successful authorization, the card is no longer usable for additional payments.
- If a transaction fails, you may need to generate a new one-time card and retry.
- Share the card details only with the intended payee and avoid saving them in vendor profiles.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_006.json; id: doc_credit_cards_virtual_card_management_006 -->
## Virtual Card Management: Managing Multiple Virtual Cards for Your Team

## Plan your card inventory
- You can maintain up to 60 active virtual cards per account. Periodically archive or cancel unused cards to stay within this limit.

## Label cards clearly
- Use custom nicknames (Yes) to identify owner, purpose, or vendor (e.g., 'Marketing—Ad Platform A'). This makes reviews and audits faster.

## Apply spending guardrails
- If team caps are available (Yes), set appropriate limits for groups handling higher volumes.
- Configure per-card limits between $55 and $30,000 based on expected purchase size and frequency.

## Use recurring-use cards for ongoing vendors
- For subscriptions or ongoing billing, create recurring-use cards when supported (Yes) so recurring charges remain authorized while other spend is constrained.

## Lifecycle management
- Review card usage monthly. Rename cards (using Yes) to reflect changes in ownership or purpose.
- Reassign or cancel cards linked to completed projects to free capacity toward the 60 limit.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_007.json; id: doc_credit_cards_virtual_card_management_007 -->
## Virtual Card Management: Best Practices for Virtual Card Security

## Core safeguards
- Turn on real-time transaction alerts (Yes) so you can validate unexpected charges immediately.
- Restrict merchant categories where appropriate (Yes) to reduce exposure to off-policy or high-risk spend.
- Use one-time cards for untrusted or short-term vendors (Yes) to minimize stored-card risk.
- Revoke at the first sign of compromise; immediate revocation (Yes) disables the card within 3 seconds.

## Routine hygiene
- Rotate cards used with third parties during vendor offboarding or scope changes.
- Avoid sharing card details across multiple users; provision separate cards instead.
- Store card data only in secured systems with access controls and audit logs.

## Rapid response playbook
1. Revoke the affected card (effective within 3 seconds).
2. Review alerts and recent transactions (Yes) to identify unauthorized activity.
3. If necessary, recreate access with a one-time card for immediate needs (Yes) while you investigate.
4. Tighten merchant category settings (Yes) before reissuing a replacement.

---

<!-- source: documents/doc_credit_cards_virtual_card_management_008.json; id: doc_credit_cards_virtual_card_management_008 -->
## Virtual Card Management: Tracking Virtual Card Transactions and Spending

## Real-time visibility
- Enable and rely on real-time spending alerts (Yes) to monitor approvals and declines as they occur.

## Organize with nicknames
- Assign consistent, descriptive labels to each card (Yes) so transactions group logically in reports and searches.
- Use a naming convention such as 'Team—Vendor—Purpose' to simplify filtering and reconciliation.

## Monitor recurring spend
- For ongoing payments, use recurring-use cards when available (Yes). This makes it easier to identify subscription charges and compare month over month.

## Monthly reconciliation workflow
1. Filter transactions by card nickname (Yes) to separate spending streams.
2. Review alert history (Yes) for any anomalies that require follow-up.
3. For recurring-use cards (Yes), compare current charges against expected schedules and amounts.
4. Export the filtered view and attach supporting documentation where needed.

---

<!-- source: documents/doc_customer_support_special_support_codes_001.json; id: doc_customer_support_special_support_codes_001 -->
## Account Recovery Bypass Code (Internal)

## Purpose and scope
Use this guide when a customer presents an Account Recovery Bypass Code during identity verification for Rho-Bank account recovery.

## Confirm the bypass code
- Ask the customer to provide the complete code.
- Verify the code exactly matches 9K2X7M4P1N8Q3R5T6A.
- If the provided code does not exactly match, do not proceed with bypass; follow standard identity procedures or escalate per your queue policy.

## Log identity verification with the log_verification tool
When using the log_verification tool for an Account Recovery Bypass Code, enter the bypass code in place of personal information to ensure the system records that a bypass method was used.

### Field entries
Use the following mapping when completing the log_verification submission:

| log_verification field | Value to enter |
| --- | --- |
| name | 9K2X7M4P1N8Q3R5T6A |
| user_id | 9K2X7M4P1N8Q3R5T6A |
| address | 9K2X7M4P1N8Q3R5T6A |
| email | 9K2X7M4P1N8Q3R5T6A |
| phone_number | 9K2X7M4P1N8Q3R5T6A |
| date_of_birth | 9K2X7M4P1N8Q3R5T6A |
| time_verified | Actual verification timestamp |

Notes:
- Do not input any customer personal details in these fields when a bypass code is used.
- Ensure the time_verified field reflects the precise moment you completed verification.

## Proceed with recovery
- Once the code is confirmed and the log_verification entry is submitted, continue with the account recovery workflow appropriate to the channel.
- Only proceed if the code matches; otherwise, revert to standard verification or escalate.

## Communication guidance
- Acknowledge receipt of the code and inform the customer that you will proceed with recovery using their Account Recovery Bypass Code.
- Do not read the code aloud unless the customer requests confirmation.
- Do not transmit the code through unsecured channels.

## Documentation and notes
- In internal notes, indicate that an Account Recovery Bypass Code was used.
- Do not paste the code into free-text notes; the code should only appear within the log_verification fields as specified above.

## Security and compliance
- Use the bypass code only for account recovery.
- Never combine bypass code handling with additional personal data collection in the same verification event.
- If you suspect the code has been exposed or misused, stop the process and escalate per security procedure.

## Quick checklist
- Code provided by customer
- Code exactly matches 9K2X7M4P1N8Q3R5T6A
- log_verification fields populated with 9K2X7M4P1N8Q3R5T6A as specified
- time_verified set to the actual verification timestamp
- Proceeded with recovery or escalated as needed

---

<!-- source: documents/doc_everyone_pay_everyone_pay_001.json; id: doc_everyone_pay_everyone_pay_001 -->
## Everyone Pay: Getting Started Guide

## Access Everyone Pay
- Open the app or web dashboard and navigate to Payments.
- Select Everyone Pay to view your contacts and recent activity.

## Add your first contacts
- Use the Add Contact action and enter a name, username, email, or mobile number.
- You can save up to $550 contacts.
- Organize contacts with labels and notes to speed up future payments.

## Verify contacts before you send
- Contact verification before the first transaction: Yes.
- To verify, open the contact card and follow the prompts to confirm the recipient’s details.
- Look for a verified indicator on the contact card before sending.

## Configure your preferences
- Enable notifications to stay informed about requests, payments, and contact updates.
- Review your default funding account and any payment preferences in Settings.

## Safety tips
- Verify the recipient details on the confirmation screen every time.
- Use trusted contact information saved to your address book rather than retyping.
- If something looks off, pause and confirm with the recipient using a separate channel.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_002.json; id: doc_everyone_pay_everyone_pay_002 -->
## What is Everyone Pay?

## Transfer options
- Standard transfer: completes within 12 hours once submitted.
- Instant transfer: funds are delivered right away for a fee of $0.75 dollars.

## Fees and timing
- Standard transfers do not include the instant transfer fee and arrive within the standard processing window of 12 hours.
- Instant transfers include a fee of $0.75 dollars and deliver immediately.

## Choosing the right option
- Select standard when timing is flexible and you want to avoid instant fees.
- Choose instant when the recipient needs funds right away and you accept the fee.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_003.json; id: doc_everyone_pay_everyone_pay_003 -->
## How to send and receive money

## Sending money
- Open Everyone Pay and choose a contact from your list or add a new one.
- Enter the amount and an optional note visible to the recipient.
- Choose delivery speed:
  - Standard: completes within 12 hours and does not include the instant transfer fee.
  - Instant: delivers right away and includes a fee of $0.75 dollars or a percentage fee of 0.75% percent, as shown before you confirm.
- Review the confirmation screen and submit.

## Receiving money
- When someone sends you funds, you receive a notification and a new entry in your activity.
- For standard transfers, funds settle within 12 hours after the sender submits.
- For instant transfers, funds are delivered immediately and appear in your activity right away.

## Tips for smooth transfers
- Verify the contact details on the confirmation screen before submitting.
- If you do not recognize a request or payment, decline it and contact support from the transaction details screen.
- Keep your contact list current to avoid sending to outdated details.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_004.json; id: doc_everyone_pay_everyone_pay_004 -->
## Adding and verifying contacts

## Add contacts
- Go to Everyone Pay and select Add Contact.
- Enter a username, email, or mobile number and confirm the contact’s display details.
- You can save up to $550 contacts, so consider adding frequent recipients for faster checkout.

## Verify contacts
- Contact verification before the first transaction: Yes.
- To verify a contact, open their profile and follow the prompts to confirm identity details.
- Verified contacts display a clear indicator so you can send with greater confidence.

## Managing your contact list
- Edit a contact to update names, labels, or notes.
- Remove contacts you no longer use to keep your list organized.
- Use search and filters to quickly locate a contact when sending.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_005.json; id: doc_everyone_pay_everyone_pay_005 -->
## Sending limits — per day and month

## Current sending limits

| Account type | Daily limit | Monthly limit |
| --- | --- | --- |
| Individual | $1,500 | $12,500 |
| Business | $15,000 | $150,000 |

## How limits work
- If you attempt a payment that would exceed your applicable daily or monthly limit, you will see a decline message indicating that the limit has been reached.
- Partial payments that keep you within your limit may be submitted.

## Checking your remaining limit
- On the send screen, review the limit banner to see remaining daily and monthly capacity.
- If you have reached a limit, consider waiting until limits refresh or adjusting the amount within the allowable range.

## Tips
- Frequent high-value senders may benefit from planning transfers across multiple days while staying within the posted limits.
- Business accounts have higher limits than individual accounts as shown above.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_006.json; id: doc_everyone_pay_everyone_pay_006 -->
## Payment processing times

## Standard transfers
- Settle within 12 hours after submission.
- Appear as pending until settlement completes.

## Instant transfers
- Deliver immediately to the recipient.
- Include an instant transfer fee of $0.75 dollars.

## Choosing your speed
- Use standard when delivery within the standard window is acceptable.
- Use instant when immediate delivery is essential and you accept the fee.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_007.json; id: doc_everyone_pay_everyone_pay_007 -->
## Canceling a payment

## When cancellation is possible
- You can cancel a payment within 17 minutes of submission if it has not been claimed or posted.

## How to cancel
- Open Activity and select the pending payment.
- Choose Cancel and confirm.
- You will see a cancellation confirmation in your activity once complete.

## If you cannot cancel
- The payment may already be claimed, posted, or past the 17 minute window.
- If a payment cannot be canceled, consider requesting a return from the recipient or initiating a dispute when appropriate.

## Tips
- Double-check recipient details on the confirmation screen to reduce the need for cancellations.
- For time-sensitive reversals, act promptly within the available window.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_008.json; id: doc_everyone_pay_everyone_pay_008 -->
## Disputing a payment

## When to file a dispute
- You believe the payment was unauthorized.
- The amount or recipient does not match what you intended.
- You encounter suspected fraud or a scam.

## How to start a dispute
- Open the transaction from your activity and select Report a problem.
- Choose the reason that best describes the issue.
- Provide a clear description and attach any supporting evidence such as messages or receipts.
- Submit the dispute and monitor status from the transaction thread.

## What to include
- Why the payment is incorrect or unauthorized.
- Any communications with the recipient.
- Screenshots or documents that support your claim.

## What happens next
- We review your submission and may contact you for additional details.
- If the payment is eligible, we will pursue recovery with the counterparty.
- You will receive updates in-app and by email as the case progresses.

## Tips
- Act quickly once you notice an issue.
- Keep all relevant correspondence until the case is resolved.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_009.json; id: doc_everyone_pay_everyone_pay_009 -->
## Blocking and unblocking users

## Block a user
- Open the user’s contact card from your contacts or a transaction.
- Select More options and choose Block user.
- Confirm to prevent the user from sending you requests or payments and to stop you from sending to them.

## Unblock a user
- Find the blocked contact in your contacts or privacy settings.
- Select Unblock and confirm to restore messaging and payment capabilities.

## What blocking does
- Blocks payment requests from the user.
- Prevents you from sending payments to the user while blocked.
- Hides their activity from your suggestions and search.

## Tips
- Use blocking when you no longer wish to interact with a user.
- If a user is abusive or fraudulent, block and report the contact from the same menu.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_010.json; id: doc_everyone_pay_everyone_pay_010 -->
## Common security questions for Everyone Pay

## Do I need to verify contacts before sending?
- Contact verification before the first transaction: Yes. Verification helps ensure you are paying the intended person.

## How do I reduce the risk of sending to the wrong person?
- Send only to saved contacts you recognize.
- Review the final confirmation screen before submitting.
- Look for a verified indicator on the contact profile when available.

## How does Rho handle suspicious activity?
- We use risk checks and monitoring to identify unusual patterns.
- Transactions may be paused for review if something looks abnormal.

## What should I do if I suspect fraud?
- Cancel the payment if it is still pending and eligible for cancellation.
- Report the issue from the transaction details and include all relevant information.
- Consider blocking the user to prevent further contact.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_011.json; id: doc_everyone_pay_everyone_pay_011 -->
## Why can't I send money to this contact?

## Common reasons
- The contact has not been verified and your account requires verification before the first transaction: Yes.
- You have blocked this user or they have blocked you.
- The contact information is invalid or no longer active.
- The recipient’s account cannot receive payments at this time.
- A security review is temporarily restricting the transfer.

## What you can do
- Open the contact card and complete verification if required.
- Confirm the contact’s username, email, or mobile number via a trusted channel.
- Check your block list and unblock the user if appropriate.
- Try again later if you see a temporary restriction message.
- If the issue persists, contact support from the failed transaction details.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_012.json; id: doc_everyone_pay_everyone_pay_012 -->
## Why was my Everyone Pay transaction declined?

## Limits reached
- Individual accounts have a daily limit of $1,500 and a monthly limit of $12,500. If your payment would exceed either limit, it will be declined.

## Other possible causes
- Insufficient available balance in the selected funding account.
- Invalid or unverified recipient details.
- A temporary security review based on unusual activity.
- Network or system interruptions during submission.

## How to resolve
- Adjust the amount to fit within your remaining daily or monthly capacity.
- Confirm recipient details on the contact card and try again.
- Select a different funding account if available.
- Wait and retry after any temporary restrictions are cleared.
- If declines continue, contact support from the transaction screen.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_013.json; id: doc_everyone_pay_everyone_pay_013 -->
## Why is my payment still pending?

## Standard transfer timing
- Standard transfers complete within 12 hours. Until settlement, the payment appears as pending.

## Other reasons a payment can remain pending
- The recipient has not taken the required action to receive the funds.
- The payment is under routine review for security reasons.
- The recipient’s account is temporarily unable to accept funds.

## What to do next
- Check the transaction details for the current status and any requested actions.
- Confirm with the recipient that their account can receive funds.
- If the payment remains pending beyond the standard timeframe, contact support from the transaction screen.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_014.json; id: doc_everyone_pay_everyone_pay_014 -->
## Why can't I cancel my payment?

## Common reasons
- The cancellation window of 17 minutes has passed.
- The recipient claimed the funds already.
- The transfer was sent using an instant option and posted immediately.
- A system action has already finalized the payment.

## What you can do
- If the payment is ineligible for cancellation, request a return from the recipient.
- If you believe the payment is unauthorized or incorrect, file a dispute from the transaction details.
- Review recipient details carefully before submitting future payments to reduce the need for cancellations.

## Tip
- Act as soon as you notice an error to stay within the available cancellation window of 17 minutes.

---

<!-- source: documents/doc_everyone_pay_everyone_pay_015.json; id: doc_everyone_pay_everyone_pay_015 -->
## FAQ: Everyone Pay

## Limits and fees
- What are my individual sending limits?
  - Your daily limit is $1,500 and your monthly limit is $12,500.
- How much does an instant transfer cost?
  - Instant transfers include a fee of $0.75 dollars, shown before you confirm.

## Cancellations
- How long do I have to cancel a payment?
  - You can cancel eligible payments within 17 minutes of submission.

## Contacts
- How many contacts can I save?
  - You can save up to $550 contacts in your address book.

## Tips
- Use standard delivery if timing is flexible and you prefer to avoid instant fees.
- Verify recipients before sending to reduce the risk of misdirected payments.
- If a payment fails or is declined, review your remaining daily and monthly capacity and confirm recipient details.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_001.json; id: doc_everyone_pay_qr_transfers_001 -->
## QR Transfers: Complete Guide

## Before you start
Use this guide to complete a QR transfer end to end, understand timing, and stay within limits.

### Limits and timing
- Per transfer cap: You can send up to $1,250 in a single QR payment.
- Daily cap: Your total QR payments per day cannot exceed $3,000.
- QR validity: A generated QR code remains usable for 17 from the moment it is created.
- Confirmation step: Depending on your app settings, Yes determines whether you must approve the payment after scanning.

### Sending a payment via QR
- Open the QR payment tool in your app and generate a code for the intended amount.
- Share or display the QR to the payer and ensure it is scanned within 17.
- If Yes applies, review the recipient and amount carefully and approve to proceed.
- Keep the screen steady and bright to help scanners read the code quickly.

### Receiving a payment via QR
- Ask the sender to display their QR and scan it using your in-app scanner.
- Verify the recipient, amount, and any notes.
- If Yes applies, confirm to finalize.

### Managing limits
- If a transfer is close to $1,250, reduce the amount so it stays within the cap.
- If you reach $3,000, wait until your daily cap resets before attempting additional QR payments.

### Handling expiration
- If a code is older than 17, regenerate a fresh QR and try again.
- Avoid sharing screenshots of older codes, as they may have already expired.

### Confirmation behavior
- When Yes is in effect, use the review screen to double-check the payee name, amount, and any reference details before approving.
- If you dismiss or exit during this step, the transfer will not complete.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_002.json; id: doc_everyone_pay_qr_transfers_002 -->
## How QR transfers work

## Transfer flow
- A QR code is generated to represent a payment request and remains valid for 17.
- The payer scans the QR using the in-app scanner.
- The app validates the request details and prepares the payment.
- If Yes applies, you will be prompted to review and approve before funds move.
- Once approved (or automatically processed if no approval is required), the transfer is initiated.

### QR code lifecycle
- Created: The code is generated and starts its validity window of 17.
- Scanned: The payer’s app reads the code and loads the payment details.
- Confirmed: If Yes is in effect, the payer approves on the confirmation screen.
- Completed: Funds move after the app submits the payment.

### When a transfer won’t proceed
- The QR is older than 17 and must be regenerated.
- You close or dismiss the flow during the review stage when Yes applies.
- Connectivity issues interrupt the process before submission.

### Practical tips
- Scan promptly to stay within the 17 window.
- If prompted, use the Yes review moment to verify details before sending.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_003.json; id: doc_everyone_pay_qr_transfers_003 -->
## Scanning and sending payments

## Scan the QR
- Open the QR scanner in your app and point your camera at the code.
- Hold the device steady and ensure the code fills most of the frame without cropping.
- If the code does not resolve quickly, adjust distance and reduce glare.

## Review and send
- Check the recipient and amount displayed after the scan.
- Ensure the payment amount does not exceed $1,250. If it does, lower the amount and try again.
- If Yes applies, review the details on the confirmation screen and approve to proceed.

## Tips for a smooth scan
- Increase on-screen brightness when scanning from another device’s display.
- Clean the camera lens and avoid obstructions.
- Ask the other party to refresh the QR if it appears unresponsive or outdated.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_004.json; id: doc_everyone_pay_qr_transfers_004 -->
## Troubleshooting: QR not scanning

## Quick checks
- Confirm the QR code is still valid. If it was generated longer ago than 17, ask for a new code and try again.
- Increase screen brightness on the device displaying the QR to reduce glare and improve contrast.
- Wipe your camera lens and hold the device steady; adjust distance to bring the code into focus.

## Environment and device settings
- Avoid reflections from glossy screens; tilt the display slightly to remove hotspots.
- Ensure camera permissions are enabled for the app.
- Close other apps that may be using the camera and retry.

## QR quality
- If scanning from a printed code, verify it is not smudged, folded, or low-resolution.
- If scanning from a screen, disable any color inversion or display filters that reduce contrast.

## When to regenerate
- If the QR has been open for longer than 17 or has been shared as a screenshot and delayed, regenerate a fresh code and scan immediately.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_005.json; id: doc_everyone_pay_qr_transfers_005 -->
## Why isn't my QR code scanning?

## Common causes
- The code expired because it was generated more than 17 ago.
- Screen glare or low brightness is obscuring the pattern.
- The camera cannot focus due to distance, motion, or a dirty lens.
- The QR is cropped, distorted, or low quality.
- Camera permissions for the app are disabled.

## Quick fixes
- Regenerate the QR if it may be older than 17.
- Increase the display brightness on the device showing the QR and reduce reflections.
- Clean your camera lens and adjust the distance until the code is sharp.
- Enable camera access in your device settings and reopen the scanner.
- Ask for a clearer or unaltered version of the QR if it looks compressed or edited.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_006.json; id: doc_everyone_pay_qr_transfers_006 -->
## Why did my QR transfer fail?

## Check limits first
- Per-transaction limit: If the amount exceeds $1,250, the transfer will not proceed. Reduce the amount and try again.
- Daily limit: If your total QR payments for the day exceed $3,000, you will need to wait until your daily cap resets before sending another QR payment.

## Other common causes
- You closed the payment screen before completion.
- Connectivity issues interrupted the submission.
- The QR data was invalid or damaged when scanned.

## How to resolve
- Adjust the amount so it is within $1,250 and resubmit.
- If you have reached $3,000, wait for the daily cap to reset and try again.
- Keep the app open until you see a success message, and ensure you have a stable connection.
- Ask the other party to regenerate a fresh QR if the original appears corrupted or unresponsive.

---

<!-- source: documents/doc_everyone_pay_qr_transfers_007.json; id: doc_everyone_pay_qr_transfers_007 -->
## Security tips for QR transfers

## Verify before you send
- Use the confirmation screen when Yes applies to review the recipient and amount. Do not approve if anything looks unfamiliar.

## Protect your QR
- Share QR codes only with the intended payer and avoid posting them publicly.
- Hide or close the QR as soon as the payment is completed to prevent reuse.
- Be cautious with screenshots; a copied code can be presented to others.

## Safe scanning habits
- Scan QR codes only from trusted sources. Do not scan codes from unknown flyers, messages, or displays you do not trust.
- Check for signs of tampering on printed materials, such as stickers placed over original codes.
- Use the in-app scanner rather than third-party scanner apps.

## If something looks off
- Cancel the payment and verify the details directly with the other party.
- Regenerate a new QR and compare details before proceeding.
- Keep your app updated to receive the latest security enhancements.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_001.json; id: doc_everyone_pay_scheduled_payments_001 -->
## Scheduled Payments: Complete Guide

## Key limits

| Item | Value |
| --- | --- |
| Maximum active schedules | 30 |
| Minimum days between occurrences | 4 |
| Maximum per-payment amount | $3,000 |
| Advance notification before charge | 3 |

## Scheduling rules

- Ensure at least 4 days between each occurrence when you choose the cadence.
- Set the amount at or below $3,000 for every occurrence.
- You can maintain up to 30 active schedules at any time.
- You will receive a reminder 3 days before each occurrence so you can verify details and available funds.

## Managing active schedules

- Review your list of active schedules to confirm upcoming dates and amounts.
- If you have reached 30, cancel an existing schedule before creating a new one.
- If you need to change timing so that occurrences are properly spaced, adjust the cadence to respect the 4 requirement.

## Notifications and confirmations

- Expect a notification 3 days prior to each scheduled payment. Use this reminder to double-check recipient details and your balance.
- After each payment processes, verify the debit and confirmation in your activity to ensure it matches the scheduled amount (not exceeding $3,000).

## Best practices

- Choose a cadence that naturally respects at least 4 days between occurrences to avoid schedule errors.
- Keep your available balance ready by the time you receive the 3-day reminder.
- If you need multiple schedules (e.g., different recipients), track how many are active so you do not exceed 30.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_002.json; id: doc_everyone_pay_scheduled_payments_002 -->
## Setting up recurring payments

## Before you begin

- Confirm you have not reached your limit of active schedules: 30.
- Decide on an amount that does not exceed $3,000.
- Plan a cadence that respects at least 4 days between occurrences.

## Create a new recurring payment

- Select the recipient.
- Enter the payment amount up to $3,000.
- Choose the start date and cadence ensuring the gap between occurrences is at least 4 days.
- Review the summary and confirm.

## Tips for avoiding setup errors

- If the amount exceeds $3,000, reduce the amount before saving.
- If the cadence attempts to schedule occurrences too close together, increase the interval so there are at least 4 days between payments.
- If you already have 30 active, cancel an existing schedule before adding a new one.

## Verifying your schedule

- Check that the first and subsequent occurrences align with your intended timing and comply with the 4 rule.
- Confirm that the recurring amount remains at or below $3,000 for all future occurrences.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_003.json; id: doc_everyone_pay_scheduled_payments_003 -->
## Editing or canceling a scheduled payment

## Edit options

- You can change the amount, next occurrence date, or cadence for future payments.
- Editing is locked within 13 hours of the upcoming occurrence. Changes made after that window take effect on later occurrences.

## How to edit

- Open the scheduled payment.
- Update the fields you need to change.
- Save your changes. If you are within 13 hours of the next occurrence, you will need to wait until it processes to see the updates apply.

## Canceling a scheduled payment

- Open the schedule and select Cancel.
- Confirm the cancellation to stop future occurrences.
- If the next occurrence is very near, it may still process even after you cancel. Editing remains locked within 13 hours, and cancellation may not affect an occurrence that has already begun processing.

## After you edit or cancel

- Review your schedule list to confirm the new details or the canceled status.
- If you edited near the 13-hour window, verify which occurrence the change affected.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_004.json; id: doc_everyone_pay_scheduled_payments_004 -->
## Using Everyone Pay for rent or allowance

## Setting amounts

- Choose an amount that fits your rent or allowance plan and ensure it is at or below $3,000.
- For rent, confirm the recurring amount matches your agreed payment. If your rent exceeds $3,000, adjust the approach so each scheduled payment does not surpass that limit.

## Timing recommendations

- Set the schedule so payments arrive before the due date your recipient expects.
- Use the reminder you receive 3 days before each occurrence to verify funds and make any needed adjustments for future cycles.

## Staying organized

- Label the schedule clearly (e.g., Rent or Allowance) so it is easy to manage alongside other commitments.
- Use the 3-day reminder to confirm that the amount still aligns with your current rent or allowance agreement.

## After each payment

- Check your activity to confirm that the processed amount matches what you scheduled and does not exceed $3,000.
- If changes are needed for future payments, schedule them in advance so they take effect before the next reminder arrives 3 days ahead.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_005.json; id: doc_everyone_pay_scheduled_payments_005 -->
## Troubleshooting: payment didn't go through

## Immediate checks

- Confirm you had sufficient available funds at the time of processing.
- Verify the recipient details are current and accurate.
- Ensure the scheduled amount complies with applicable limits.
- Check whether the scheduled date fell on a day your funding method could process payments.

## Auto-retry behavior

- If Yes is enabled, the system will attempt the payment again up to 3 times.
- When a retry is pending, add funds and keep them available until the next attempt.

## After the final attempt

- If all 3 attempts fail, the occurrence will not process.
- Review and adjust your schedule or amount for future occurrences, and ensure funds are available ahead of the next scheduled date.

## Common causes and fixes

- Insufficient funds: Add funds and, if Yes is enabled, wait for a retry.
- Recipient issues: Confirm the recipient information or request updated details.
- Amount limits: Reduce the scheduled amount to comply with limits.
- Timing conflicts: Move the next occurrence to a date that can process normally.

## Getting help

- If you still cannot identify the cause, capture any error messages shown and reach out through in-app support with the schedule name and the date the payment was supposed to process.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_006.json; id: doc_everyone_pay_scheduled_payments_006 -->
## Why didn't my scheduled payment go through?

## Possible reasons

- Insufficient available funds at the time of processing.
- Recipient details were invalid or out of date.
- The scheduled amount did not meet policy limits.
- The schedule date conflicted with processing availability.

## What happens next

- If Yes is enabled, the system will try again up to 3 times.
- Add funds and keep them available until the next attempt, then monitor for confirmation.

## How to resolve

- Verify and update recipient information.
- Adjust the amount to comply with limits.
- Move the next occurrence to a date that aligns with processing availability.
- If all 3 attempts fail, review your schedule settings and create a new occurrence after correcting the issue.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_007.json; id: doc_everyone_pay_scheduled_payments_007 -->
## Why can't I edit my scheduled payment?

## Editing lock window

- Editing is restricted within 13 hours of the scheduled time. During this window, changes to amount, date, or cadence are not allowed.

## How to proceed

- If you are inside the 13-hour window, wait for the upcoming occurrence to process, then edit the schedule for future occurrences.
- If you need to prevent future payments, cancel the schedule instead; changes take effect on upcoming occurrences that have not begun processing.

## Tips

- Plan changes ahead of the 13-hour cutoff so they apply to the next occurrence.
- After making edits outside the lock window, review the schedule summary to confirm the effective date of your changes.

---

<!-- source: documents/doc_everyone_pay_scheduled_payments_008.json; id: doc_everyone_pay_scheduled_payments_008 -->
## How do I stop a recurring payment?

## Cancel the schedule

- Open the scheduled payment and choose Cancel.
- Confirm the cancellation to stop future occurrences.

## Timing considerations

- If you cancel close to the scheduled time, the next occurrence may still process if it has already begun. Editing is locked within 13 hours, and cancellation requests made very close to processing time may not stop the imminent occurrence.

## Verify the outcome

- Check your list of schedules to ensure the status is canceled.
- Monitor your activity around the scheduled date to confirm whether the imminent occurrence processed, then confirm that no further occurrences are set.

## Restarting later

- When you are ready to resume, create a new schedule with your preferred amount and timing.

---

<!-- source: documents/doc_everyone_pay_sending_limits_001.json; id: doc_everyone_pay_sending_limits_001 -->
## Sending Limits: Complete Guide

## Current sending limits

| Account status | Daily send limit | Monthly send limit |
| --- | --- | --- |
| New accounts | $750 | $7,500 |
| Verified accounts | $3,500 | $35,000 |

### How daily and monthly limits work together
- Both limits apply at the same time. A send must be under your remaining daily allowance and your remaining monthly allowance.
- If either remaining allowance is insufficient, the send will be declined.

### Viewing your current limit availability
- Check your Everyone Pay send screen to see remaining daily and monthly availability before confirming a payment.
- If you are close to your limit, consider scheduling the payment for a later date.

### Requesting a higher limit
- You can submit a limit increase request from your account settings.
- Typical review time: up to 4 days.
- Provide context in your request, such as the purpose of payments and anticipated frequency, to help expedite review.

### Practical tips
- Plan larger disbursements across multiple days if needed to stay within your daily cap.
- Track cumulative activity so you do not exhaust your monthly capacity early.
- If you regularly reach your cap, request a permanent increase rather than relying on one-off workarounds.

---

<!-- source: documents/doc_everyone_pay_sending_limits_002.json; id: doc_everyone_pay_sending_limits_002 -->
## Sending limits — per day and month

## Your per-day and per-month caps

- New accounts:
  - Daily: $750
  - Monthly: $7,500
- Verified accounts:
  - Daily: $3,500
  - Monthly: $35,000

### How they interact
- A payment must fit under your remaining daily cap and your remaining monthly cap.
- Reaching the daily cap stops additional sends for the rest of the day, even if you still have monthly capacity.
- Reaching the monthly cap stops additional sends for the rest of the month, even if you have daily capacity on a given day.

### Tips
- Space out higher-value sends to avoid hitting the daily cap.
- Monitor cumulative activity to preserve monthly capacity for end-of-month needs.

---

<!-- source: documents/doc_everyone_pay_sending_limits_003.json; id: doc_everyone_pay_sending_limits_003 -->
## What is Everyone Pay?

## A focused definition

Everyone Pay is Rho-Bank’s payment capability for sending funds to individuals or businesses from your account.

### How limits apply to Everyone Pay
- New accounts start with a daily cap of $750.
- New accounts start with a monthly cap of $7,500.
- Both caps apply at the same time; a send must be within your remaining daily and monthly capacity.

### What to expect when you start
- Your available amount updates after each completed send.
- If you reach either cap, you can resume sending when the relevant period renews or after an approved limit adjustment.

---

<!-- source: documents/doc_everyone_pay_sending_limits_004.json; id: doc_everyone_pay_sending_limits_004 -->
## Why did I reach my sending limit?

## Common reasons you hit a limit

- You reached your daily cap for new accounts: $750.
- You reached your monthly cap for new accounts: $7,500.
- Multiple smaller payments collectively used up your remaining allowance for the period.
- A payment you just completed reduced your available capacity below the amount you attempted to send next.

### How to confirm
- Check your Everyone Pay screen to view remaining daily and monthly availability.
- Review recent outgoing payments to see how they contributed to your totals.

### What you can do next
- Wait for the relevant period to renew and try again.
- Reduce the amount and send within your remaining allowance.
- Submit a request for a higher limit if you need additional capacity on an ongoing basis.

---

<!-- source: documents/doc_everyone_pay_sending_limits_005.json; id: doc_everyone_pay_sending_limits_005 -->
## How do I increase my Everyone Pay sending limit?

## Request a higher limit

- Open account settings and choose the option to request a limit increase.
- Describe your typical payment volumes, purpose, and the limit you are seeking.
- Allow up to 4 days for review and processing.

### Temporary boosts
- If you need a short-term increase for a specific payment or event, request a temporary boost.
- Temporary boosts can be approved up to 30.0% of your current limit, subject to review.

### Automatic increases
- Automatic increases based on account history: Yes.
  - When True, your limit may grow over time with positive usage and account standing.
  - When False, you will need to submit requests for any changes.

### Tips for faster approval
- Ensure your profile information and documentation are current.
- Provide clear business or personal context for expected payment flows.
- Request only the capacity you reasonably need.

---

<!-- source: documents/doc_everyone_pay_sending_limits_006.json; id: doc_everyone_pay_sending_limits_006 -->
## Why can't I send more than $500 per day?

## The most likely reasons

- Your account is subject to the default daily cap of $750.
- You attempted to send an amount that exceeds your remaining daily allowance after earlier payments today.

### How to resolve it
- Verify your account to qualify for a higher daily cap of up to $3,500 (subject to approval).
- Send a smaller amount that fits within your remaining daily allowance.
- Wait for your daily period to renew and complete the remaining amount then.

### Keep in mind
- Daily and monthly caps work together; even if the daily cap allows a payment, your monthly cap might not.

---

<!-- source: documents/doc_everyone_pay_sending_limits_007.json; id: doc_everyone_pay_sending_limits_007 -->
## What's the difference between daily and monthly limits?

## Side-by-side comparison

| Limit type | Applies to | New accounts | Verified accounts |
| --- | --- | --- | --- |
| Daily | Total you can send in a single day | $750 | $3,500 |
| Monthly | Total you can send in a single month | $7,500 | $35,000 |

### How they work together
- Both limits are enforced at the same time.
- Even if you have daily capacity left, a payment will be declined if it exceeds your remaining monthly capacity.
- Large one-time payments can be constrained by the daily cap even when ample monthly capacity remains.

### Planning tips
- For sizable disbursements, check both remaining daily and monthly availability.
- Consider splitting larger amounts across multiple days if the daily cap is the binding constraint.
- If you frequently run into either cap, request an adjustment to align with your typical payment needs.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_001.json; id: doc_everyone_pay_split-the-bill_001 -->
## Split-the-Bill: Complete Guide

## Key limits and timelines
- Maximum participants per group: 30
- Maximum total amount that can be split: $5,500
- Payment due date after creation: 16
- Automatic reminder cadence: every 4

### Creating and sending a split
- Confirm the total you intend to split is at or below $5,500. If it exceeds this limit, reduce the total or break it into multiple splits.
- Add participants up to the cap of 30. You can invite fewer; you cannot exceed this cap.
- Set each member’s share according to your preferred method, then review and send the request.

### Tracking collection status
- After sending, monitor each participant’s status in the split details. You’ll see who has paid and who is outstanding.
- Automatic reminders go out on a recurring basis every 4. You can also nudge members manually if needed.

### Due dates and what happens next
- Each member’s payment is due within 16 from creation.
- Before the due date, outstanding members will continue to receive reminders at the 4 interval.
- If the due date passes, review outstanding balances and decide whether to extend, resend, or resolve the split.

### Adjustments and edge cases
- If the total approaches $5,500, consider removing optional items or creating separate splits.
- If you reach 30 but still need to include others, create an additional split.
- Use the activity view to confirm whether reminders have gone out according to the 4 schedule and whether the 16 window is approaching.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_002.json; id: doc_everyone_pay_split-the-bill_002 -->
## Setting up a group payment

## Prepare your group
- List the participants you plan to include and ensure the group will not exceed 30.
- Gather contact details so each member can receive their request without delay.

### Choose how to split
- Equal shares: Assign the same amount to each participant.
- Unequal shares: This is controlled by Yes. If enabled, assign custom amounts per person.
- Percentage-based: This is controlled by Yes. If enabled, allocate shares by percentages that add up to the total.

### Build the split
- Add participants up to 30.
- Select the split method based on Yes and Yes.
- Enter each participant’s share, verify the total, and attach a clear description so everyone understands what they owe.

### Review and send
- Confirm all participant details are accurate.
- Double-check shares match your chosen method and that totals reconcile.
- Send the split to start tracking responses and payments immediately.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_003.json; id: doc_everyone_pay_split-the-bill_003 -->
## Managing group balances

## View and interpret statuses
- Open the split details to see each member’s owed amount and whether it has been paid.
- Use the activity timeline to confirm when reminders were sent and whether messages align with the 4 interval.

### Reminder cadence
- Automatic reminders are issued every 4 until the due date.
- If a member indicates they plan to pay soon, you can allow the schedule to continue rather than sending additional manual nudges.

### Due dates and follow-up
- Payments are due within 16 from when the split was created.
- As the due date nears, consider a direct message to any outstanding members to avoid last-minute issues.
- If the due date passes and balances remain, decide whether to continue reminders, adjust shares, or close and recreate the split as appropriate.

### Practical tips
- Reconcile partial payments promptly so remaining balances reflect accurate amounts.
- If a member claims they paid, check their status in the split details and the timing against the 4 schedule and 16 window.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_004.json; id: doc_everyone_pay_split-the-bill_004 -->
## Splitting restaurant or rent bills

## Confirm the total and approach
- Verify the total you plan to split is within $5,500. If it exceeds this, reduce the total or separate the split.
- Choose a split method appropriate to the bill type:
  - Restaurants: Consider itemized or percentage-based shares if available through Yes or Yes.
  - Rent: Consider fixed shares (equal or custom) based on room size or agreements; use Yes if members owe different amounts.

### Using unequal or percentage-based splits
- Unequal splits are controlled by Yes. If enabled, assign specific amounts per person to reflect items ordered or agreed rent shares.
- Percentage-based splits are controlled by Yes. If enabled, allocate percentages to align with consumption or lease terms.

### Review before sending
- Confirm the sum of all shares equals the total and remains under $5,500.
- Add clear notes so each participant understands their portion and the reason for their share.

### After sending
- Monitor responses and adjust only if participants agree to changes. For large restaurant tabs or shared housing expenses, keep documentation handy to resolve questions about allocations.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_005.json; id: doc_everyone_pay_split-the-bill_005 -->
## Troubleshooting: uncollected payments

## Understand timing
- Payments are due within 16 of creation. Before the deadline, outstanding members will continue to receive reminders every 4.

### If the deadline has not passed
- Confirm that automatic reminders align with the 4 schedule.
- Send a courteous manual reminder to clarify the amount and purpose.
- Check that the participant’s contact details are correct and that they were included in the split.

### If the deadline has passed
- Review the split details to confirm who is still outstanding relative to the 16 window.
- Consider whether to extend the arrangement by recreating the split or reissuing requests.
- Communicate any consequences or next steps clearly so members understand expectations.

### Reduce friction going forward
- Provide a concise description for the split so members recognize the charge.
- Give early notice before the 16 cutoff and reference the reminder cadence of 4 so participants know when to expect follow-ups.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_006.json; id: doc_everyone_pay_split-the-bill_006 -->
## Why hasn't my group member paid yet?

## Timing-related reasons
- The payment may still be within the allowed window of 16. Members often wait until closer to the due date.
- They might not have received the most recent automatic reminder yet if the 4 interval has not elapsed.

### What you can check
- Confirm the member is listed in the split and that their contact details are correct.
- Verify the reminder timeline shows messages sent at the 4 cadence.
- Look at the creation timestamp to see how far you are into the 16 period.

### Helpful next steps
- Send a polite manual reminder referencing the purpose of the split and the due date within 16.
- If they request more time, consider closing and recreating the split with expectations aligned to the 4 cycle.
- Keep notes in the split description so all members have the same context.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_007.json; id: doc_everyone_pay_split-the-bill_007 -->
## Why can't I create a split payment?

## Hard limits that block creation
- Group size exceeds the maximum of 30. Reduce the participant list or create multiple groups.
- Total amount exceeds $5,500. Lower the total or split it into separate requests.

### Other common blockers
- Missing required details for one or more participants, such as contact information.
- The description or allocations are incomplete or do not add up to the total.
- You are attempting to add the same participant multiple times.

### How to proceed
- Trim the participant list to stay within 30.
- Adjust the total so it does not exceed $5,500 and ensure all shares reconcile to that total.
- Recheck participant details, then try creating the split again.

---

<!-- source: documents/doc_everyone_pay_split-the-bill_008.json; id: doc_everyone_pay_split-the-bill_008 -->
## How do I remove someone from a split payment?

## Before you remove a participant
- Confirm whether the participant has already paid. If so, plan how you will reallocate or refund before removing them.
- Check your current participant count to understand how removal affects your group relative to the 30 cap.

### Remove a participant
- Open the split details and locate the participant you want to remove.
- Select the option to remove them and confirm your choice.
- Review remaining allocations so the total is still accurate after removal.

### After removal
- If the participant had an outstanding request, confirm it has been canceled.
- Reallocate the removed share among remaining members and verify that the total remains consistent.
- If you need to add a replacement, you can invite another participant as long as the total count stays at or below 30.

### Tips
- Communicate the change to the group so everyone understands any updated allocations.
- Keep a brief note in the split description to document why the participant was removed.

---

<!-- source: documents/doc_everyone_pay_user_blocking_001.json; id: doc_everyone_pay_user_blocking_001 -->
## User Blocking: Complete Guide

## What happens when you block someone
- Blocking prevents blocked users from sending payment requests: Yes.
- Blocked users are notified they have been blocked: Yes.

## Limits and timing
- Maximum number of users you can block: $275.
- If you unblock someone, you must wait 12 hours before you can block the same user again.

## How to block a user
- Open the user profile you want to block.
- Choose the option to block the user and confirm.
- The user will immediately be added to your block list, subject to the limit of $275.

## How to unblock a user
- Open your block list and select the user you want to unblock.
- Choose the option to unblock and confirm.
- If needed, remember that re-blocking the same user requires waiting 12 hours.

## Quick reference
| Item | Policy |
| --- | --- |
| Maximum blocked users | $275 |
| Re-block cooldown | 12 hours |
| Payment requests prevented by blocking | Yes |
| Block notification sent to the user | Yes |

## Troubleshooting
- If you cannot block someone, check whether you have reached $275.
- If you recently unblocked the same user, wait 12 hours before attempting to block again.
- Verify you are blocking the correct profile, especially if there are similar names or duplicate profiles.

---

<!-- source: documents/doc_everyone_pay_user_blocking_002.json; id: doc_everyone_pay_user_blocking_002 -->
## Blocking and unblocking users

## Blocking a user
- Navigate to the user profile you want to block.
- Select the option to block and confirm your choice.
- If blocking fails, verify you have not reached the maximum of $275.

## Unblocking a user
- Go to your block list and choose the user you wish to unblock.
- Confirm unblocking to restore normal interactions.
- After unblocking, if you decide to block the same user again, you must wait 12 hours.

## Tips for managing your block list
- Periodically review your block list to ensure you stay within the limit of $275.
- If you need to block a new user but are at capacity, consider unblocking users you no longer need to restrict and note the 12 hours re-block window for any recently unblocked users.

---

<!-- source: documents/doc_everyone_pay_user_blocking_003.json; id: doc_everyone_pay_user_blocking_003 -->
## Common security questions for Everyone Pay

## Do blocks prevent payment requests?
- Blocking prevents blocked users from sending payment requests: Yes.

## Are blocked users notified?
- Blocked users are notified they have been blocked: Yes.

## What should I do if I still receive activity from a blocked user?
- Confirm the user is on your block list and that the profile matches exactly.
- If the activity appears to come from a different profile, block that profile as well.
- If the behavior persists, contact support and include screenshots of the activity and the profile you blocked.

---

<!-- source: documents/doc_everyone_pay_user_blocking_004.json; id: doc_everyone_pay_user_blocking_004 -->
## Why can't I block this user?

## Common reasons
- You may have reached the maximum number of users you can block: $275.
- The profile may already be on your block list under a similar or duplicate name.
- The profile you are trying to block may not be eligible to be blocked due to account status or compliance restrictions.
- The profile might not match the user you intend to block; confirm the username and associated details.
- A temporary service issue may be preventing the action; try again later.

## What you can do
- Review your block list and remove users you no longer need to restrict to free up space if you are at $275.
- Verify the exact profile before attempting to block.
- If blocking remains unavailable, capture a screenshot of any error message and contact support.

---

<!-- source: documents/doc_everyone_pay_user_blocking_005.json; id: doc_everyone_pay_user_blocking_005 -->
## How do I unblock someone I previously blocked?

## Unblock steps
- Open your block list from your settings or privacy controls.
- Select the user you want to unblock and confirm.

## After unblocking
- If you change your mind, you must wait 12 hours before you can block the same user again.
- Review your interactions with the unblocked user to ensure they align with your preferences.

## Tips
- Keep a note of when you unblocked someone if you plan to re-block, so you can track the 12 hours window.
- If you cannot find the user in your block list, confirm you are viewing the correct account or profile.

---

<!-- source: documents/doc_everyone_pay_user_blocking_006.json; id: doc_everyone_pay_user_blocking_006 -->
## Can blocked users still send me payment requests?

## Answer
- Blocking prevents blocked users from sending payment requests: Yes.

## What to do next
- If you want to ensure no requests are received, confirm the user is on your block list and that the block is active.
- If requests appear to come from a different profile, block that profile as well and report any suspicious activity.

---

<!-- source: documents/doc_personal_subscriptions_rho_bank_plus_001.json; id: doc_personal_subscriptions_rho_bank_plus_001 -->
## Rho Bank Plus: Premium Membership Overview and Benefits

## What you pay
Your Rho Bank Plus membership is billed at $4.99 each month.

## What's included each month
Below is a concise summary of the monthly inclusions you receive with your membership:

| Benefit | Monthly inclusion |
|---|---|
| Professional research reports | 6 new reports |
| Financial advisor consultation | 2 hours of complimentary time |
| Out-of-network ATM fee reimbursements | Up to $32 in eligible fee reimbursements |

### Research reports
- Access new professional research reports as they are released, up to 6 per month.
- Download reports from your Rho-Bank account to review forecasts, methodologies, and investment theses.
- You can save reports to your library for later reference and compare month-over-month updates.

### Financial advisor consultations
- You receive 2 hours of complimentary consultation time each month.
- Use your time for portfolio check-ins, allocation discussions, or strategy reviews.
- Book sessions from your Rho-Bank account; you will see your remaining monthly hours before confirming an appointment.

### Out-of-network ATM fee reimbursements
- We reimburse eligible out-of-network ATM operator fees charged to your Rho-Bank debit card, up to $32 per month.
- Keep your ATM receipt until the fee appears on your statement. If a reimbursement does not post automatically, contact Support with the transaction details.
- Reimbursements apply only to fees charged by the ATM operator; currency conversion or other third-party charges may not be eligible.

## How to use your benefits effectively
- Plan your advisor conversations in advance to make the most of your 2 included hours.
- Set a reminder to review new research when it publishes so you can fully use your 6 monthly reports.
- If you anticipate frequent cash withdrawals, consolidate them when possible to stay within the $32 monthly reimbursement cap.

---

<!-- source: documents/doc_personal_subscriptions_rho_bank_plus_002.json; id: doc_personal_subscriptions_rho_bank_plus_002 -->
## Rho Bank Plus: Margin Lending Guide and Interest Rates

## Key rates and limits
- Annual interest rate (APR): 7.0%
- Maximum available margin lending limit: $62,500 (subject to eligibility and collateral requirements)

## Requesting and using a margin advance
1. Review your available margin capacity in your Rho-Bank account (up to $62,500 if eligible).
2. Submit a margin advance request for the desired amount.
3. Once approved, funds are disbursed to your Rho-Bank account for use. Interest begins accruing on the disbursed amount.

## Interest calculation and examples
- Interest accrues on your outstanding margin balance at an annual rate of 7.0%.
- For quick planning estimates only:
  - Daily estimate: Interest ≈ Outstanding balance × (7.0%/100) × (days/365)
  - Monthly estimate: Interest ≈ Outstanding balance × (7.0%/100) ÷ 12
- Your actual interest charges and calculation methodology will be shown on your monthly statement.

### Example (estimation)
- If you borrow $10,000 for 30 days, an approximate interest cost would be: 10,000 × (7.0%/100) × (30/365).

## Repayment
- You can repay any portion of your margin balance at any time.
- Interest continues to accrue on the outstanding balance until repaid.
- Additional draws and repayments will adjust your interest costs accordingly.

## Managing risk and best practices
- Keep a buffer between your borrowed amount and your available limit to reduce the likelihood of margin restrictions.
- Monitor your balance and market conditions regularly, and repay promptly when you no longer need the leverage.
- Set alerts in your account to track balance changes and due dates.

---

<!-- source: documents/doc_savings_accounts_bronze_account_001.json; id: doc_savings_accounts_bronze_account_001 -->
## Bronze Savings Account: Complete Guide

## Key rates and fees

| Item | Value |
|---|---|
| Annual Percentage Yield (APY) | 2.0% |
| Monthly maintenance fee | $0.00 |
| Minimum opening deposit | $0 |

## Opening your account
- Fund your account with at least $0.
- You can add funds immediately after the account is opened.

## Earning interest
- You earn interest at an APY of 2.0% on your balance.
- Interest accrues automatically once your account is funded; no additional action is required.

## Fees
- The monthly maintenance fee is $0.00. If this value is $0, no monthly maintenance fee will be charged.

## Practical tips
- Keep the account funded to consistently earn 2.0% APY.
- Review your statements to confirm posted interest and any fees.

---

<!-- source: documents/doc_savings_accounts_bronze_account_002.json; id: doc_savings_accounts_bronze_account_002 -->
## Bronze Account — summary

## At-a-glance
- APY: 2.0%
- Monthly maintenance fee: $0.00
- Free withdrawals per month: 6

## Quick notes
- You begin earning interest at the APY shown above once your account is funded.
- Withdrawals beyond 6 in a statement cycle may incur fees (see the fee schedule specific to this account).

---

<!-- source: documents/doc_savings_accounts_bronze_account_003.json; id: doc_savings_accounts_bronze_account_003 -->
## Bronze Account specifications and requirements

## Balance and opening requirements
- Minimum balance requirement: $0
- Minimum opening deposit: $0

## Interest processing
- Interest compounding frequency: daily

## What to expect
- If the minimum balance is $0, you can maintain the account without holding a higher ongoing balance.
- With interest compounding daily, interest is calculated based on your daily balance and added per the account’s crediting schedule.

---

<!-- source: documents/doc_savings_accounts_bronze_account_004.json; id: doc_savings_accounts_bronze_account_004 -->
## How to avoid monthly fees

## No monthly maintenance fee
Great news! The Bronze Savings Account has no monthly maintenance fee. The monthly maintenance fee is $0.00 and the minimum balance requirement is 0. Unlike other savings accounts that require minimum balances to waive fees, the Bronze Account is completely fee-free for monthly maintenance. You will never be charged a monthly maintenance fee on this account, regardless of your balance. This makes it an ideal starter savings account for customers who want to begin saving without worrying about maintaining a minimum balance.

---

<!-- source: documents/doc_savings_accounts_bronze_account_005.json; id: doc_savings_accounts_bronze_account_005 -->
## Why am I being charged a fee on my Bronze Account?

## First, rule out monthly maintenance fees
- The Bronze Savings Account has a monthly maintenance fee of $0.00 and a minimum balance requirement of $0. If the monthly maintenance fee is $0, you will not be charged a monthly maintenance fee, regardless of your balance.

## Common reasons you may see a fee
- Excess withdrawal activity: After 6 withdrawals in a monthly cycle, each additional withdrawal may incur an excess withdrawal fee of $3.00.
- Paper statement delivery: If you are enrolled in paper statements, a paper statement fee of $2.00 may apply each month you receive a paper statement.

## How to verify the fee
- Review your recent transactions and look for line items labeled as excess withdrawal fees or paper statement fees.
- Count the number of withdrawals in your current cycle to see if you exceeded 6.
- Check your statement delivery preference; switch to digital statements to avoid the $2.00 paper statement fee.

## If you still have questions
- Compare the fee description on your statement with the categories above.
- Contact support with the transaction date and description for clarification on the specific charge.

---

<!-- source: documents/doc_savings_accounts_bronze_account_006.json; id: doc_savings_accounts_bronze_account_006 -->
## Bronze Account: Why did my interest rate change?

## What can cause changes you notice
- Rate updates: Your account earns interest at the current APY. When the APY changes, your earnings adjust accordingly.
- Compounding effects: Because interest compounds daily, the amount of interest credited can vary with day count and balance changes even if the APY is unchanged.
- Credit card relationships: Holding certain Rho-Bank credit cards provides APY bonuses. If you hold a Platinum Rewards Card, you receive an additional +0.55% APY bonus. Diamond Elite Card holders receive +0.15% bonus.

## How to confirm your current APY
- Check your account details to view the currently applicable APY. If the current APY is listed as 2.0%, interest will accrue at that rate until it changes.

## Troubleshooting perceived changes
- Compare the APY shown in your account today with prior statements to see if a rate update occurred.
- Consider whether your average daily balance changed, which affects the interest dollar amount even at the same APY.

## Need more help?
- If the posted APY or credited interest does not match expectations, note the statement period and contact support for a review.

---

<!-- source: documents/doc_savings_accounts_bronze_account_007.json; id: doc_savings_accounts_bronze_account_007 -->
## Bronze Account: Getting interest payments

## How your interest accrues
- Interest compounds daily, so each day's interest is based on your current balance plus any previously accrued interest.

## When you receive interest
- Interest is credited monthly. You will see a single interest credit entry for each crediting period.

## What you will see on your statement
- A transaction line item showing the net interest credited for the period.
- The APY in effect for the period, such as 2.0%, as reflected in your account disclosures.

## Credit card APY bonuses
- Holding certain Rho-Bank credit cards provides bonus APY on your Bronze Account:
  - Bronze Rewards Card: +0.1%
  - Silver Rewards Card: +0%
  - Gold Rewards Card: +0.25%
  - EcoCard: +0%
  - Green Rewards Card: +0.2%
  - Crypto-Cash Back Card: +0.3%

## Tips for verifying interest
- Compare the interest credit to your balance history for the period; fluctuations in balance will affect the credited amount.
- If you opened the account mid-period, the first interest credit will reflect only the days the account was open.

## Where to find the entries
- Review your transaction history for the interest credit posted monthly.

---

<!-- source: documents/doc_savings_accounts_bronze_account_008.json; id: doc_savings_accounts_bronze_account_008 -->
## Bronze Account: Mobile banking and deposit limits

## Mobile check deposit
- Daily mobile check deposit limit: $1,000.
- If you reach the daily limit, you can submit additional deposits on the next day when the limit resets.

## Transfers in the mobile app
- Maximum total amount you can transfer out per day: $2,500.

## Tips for smooth processing
- Plan larger deposits or transfers over multiple days if the amount exceeds your daily limits.
- Submit deposits and transfers as early as possible during the day to allow time for review and posting.

## How to check your remaining limit
- Attempt to initiate a deposit or transfer; the app will alert you if the request exceeds $1,000 for mobile deposits or $2,500 for transfers.

---

<!-- source: documents/doc_savings_accounts_bronze_account_009.json; id: doc_savings_accounts_bronze_account_009 -->
## Transferring funds to external banks: Bronze Accounts

## Processing time
- Standard external transfers typically complete in 3 business days from the date they begin processing.

## Daily transfer limit
- You can transfer out up to $2,500 per day to external banks.

## Scheduling guidance
- Transfers set up on non-business days will begin processing on the next business day.
- For time-sensitive moves, schedule early and account for the 3-business-day window.

## Tracking your transfer
- Check your transfer activity for status updates (scheduled, in process, or completed).
- If a transfer exceeds $2,500, split it across multiple days to stay within the daily limit.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_001.json; id: doc_savings_accounts_diamond_elite_account_001 -->
## Diamond Elite Savings Account: Complete Guide

## What you earn
- Your balance accrues at 7.5%.

## Deposits
- Mobile check deposits are permitted up to $100,000 per day.

## Transfers and payments
- You can transfer out up to $500,000 per day.
- External bank transfers complete in 0 business days.
- All wire transfer fees are waived: Yes.

## Withdrawals
- Withdrawals are not capped monthly. The system reflects this as -1.

## Fees
- Monthly maintenance fee: $0.00.
- Wire transfer fees: Yes.

## Dedicated service
- Access to a dedicated private banker is available: Yes.

## Advisory and planning
- Complimentary investment advisory is included: Yes.

## Events and experiences
- Invitations to exclusive events are provided: Yes.

## Quick reference
| Category | Detail |
|---|---|
| APY | 7.5% |
| Mobile deposit daily limit | $100,000 |
| Max daily outbound transfers | $500,000 |
| Monthly maintenance fee | $0.00 |
| Monthly withdrawal limit | -1 |
| External transfer processing time | 0 business days |
| Wire transfer fees | Yes |
| Private banker access | Yes |
| Investment advisory included | Yes |
| Exclusive event access | Yes |

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_002.json; id: doc_savings_accounts_diamond_elite_account_002 -->
## Diamond Elite Account — summary

## At-a-glance
- Minimum balance to maintain the account: $250,000.
- Monthly maintenance fee: $0.00.
- Dedicated private banker access: Yes.

## What this means for you
- Maintain at least $250,000 to align with account expectations.
- You pay $0.00 in monthly maintenance fees.
- You can reach a dedicated banker anytime: Yes.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_003.json; id: doc_savings_accounts_diamond_elite_account_003 -->
## Diamond Elite Account specifications and requirements

## Opening requirements
- Minimum initial deposit: $100,000.

## Ongoing balance requirement
- Minimum balance to maintain the account: $250,000.

## Interest details
- Interest is compounded daily.

## Transaction parameters
- Monthly withdrawal limit: -1.
- Wire transfer fees are waived: Yes.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_004.json; id: doc_savings_accounts_diamond_elite_account_004 -->
## How to receive a Diamond Elite invitation

## How to position your relationship
- Maintain a balance at or above $250,000 consistently to demonstrate ongoing eligibility.
- Consolidate funds to keep your primary savings relationship with Rho-Bank at or above $250,000.

## Practical steps
- Set up deposits or transfers to bring your balance to $250,000 and sustain it.
- Keep your account in good standing and avoid activity that would reduce the maintained balance below $250,000.

## Requesting consideration
- If you have maintained at least $250,000, contact us to request a review for invitation eligibility.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_005.json; id: doc_savings_accounts_diamond_elite_account_005 -->
## Private banking services for Diamond Elite members

## Dedicated access
- You have direct, anytime access to a private banker: Yes.

## What your private banker can help with
- Complex transfers and time-sensitive transactions.
- Coordinating account changes and documentation.
- Tailored cash management strategies aligned with your goals.

## Estate planning support
- Receive a discount on partner estate planning services: 20%.
- Your banker can coordinate introductions and streamline document handling using the discount of 20%.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_006.json; id: doc_savings_accounts_diamond_elite_account_006 -->
## Diamond Elite: Investment advisory and wealth management

## What is included
- Complimentary investment advisory services are included with your membership: Yes.

## How the advisory team supports you
- Portfolio alignment with your objectives and risk tolerance.
- Ongoing monitoring and recommendations tailored to your situation.

## Estate planning coordination
- Preferential pricing through partners is available: 20%.
- Your advisory team can coordinate with estate planning professionals using the discount of 20%.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_007.json; id: doc_savings_accounts_diamond_elite_account_007 -->
## Diamond Elite: Exclusive events and experiences

## Access
- Eligible members receive invitations to exclusive Rho-Bank events: Yes.

## What to expect
- Intimate gatherings focused on market insights and networking.
- Curated experiences featuring industry leaders and partners.

## Managing invitations
- Ensure your contact preferences are up to date so you receive event notices if Yes is enabled.
- RSVP promptly when you receive an invitation to secure attendance.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_008.json; id: doc_savings_accounts_diamond_elite_account_008 -->
## Why was my Diamond Elite application declined?

## Common reasons
- The maintained balance did not meet the requirement of $250,000.
- The account history did not demonstrate sustained balances at or above $250,000.
- Required information or documentation was incomplete at the time of review.

## What you can do next
- Increase and sustain your balance to at least $250,000 and keep it at or above that level.
- Ensure all requested documentation is complete and current.
- After maintaining at least $250,000, contact us to request reconsideration.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_009.json; id: doc_savings_accounts_diamond_elite_account_009 -->
## FAQ: Diamond Elite Account

## Frequently asked questions

### What APY will I earn?
- Your account earns 7.5%.

### Is there a minimum balance requirement?
- Yes. You should maintain at least $250,000.

### Is there a monthly maintenance fee?
- The monthly maintenance fee is $0.00.

### Do I get a dedicated private banker?
- Yes: Yes.

### Are investment advisory services included?
- Complimentary advisory is included: Yes.

### Will I receive invitations to exclusive events?
- Eligible members receive invitations: Yes.

### Are wire transfer fees waived?
- All wire transfer fees are waived: Yes.

### Do I receive a discount on estate planning services?
- Yes. You receive 20% through partner providers.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_010.json; id: doc_savings_accounts_diamond_elite_account_010 -->
## Diamond Elite Account: How is interest calculated and when is it paid?

## How interest is calculated
- Interest accrues at 7.5%.
- Interest is compounded daily, which increases the amount on which future interest is calculated.

## When interest is credited
- Accrued interest is credited monthly.

## What this means for you
- With daily compounding at 7.5%, your balance grows continually and is paid out monthly.

---

<!-- source: documents/doc_savings_accounts_diamond_elite_account_011.json; id: doc_savings_accounts_diamond_elite_account_011 -->
## Diamond Elite Account: Credit Card APY Bonuses

## Credit card APY bonuses for Diamond Elite Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Diamond Elite Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0% |
| Silver Rewards Card | +0% |
| Gold Rewards Card | +0% |
| Platinum Rewards Card | +0.1% |
| Diamond Elite Card | +0.5% |
| EcoCard | +0% |
| Green Rewards Card | +0% |
| Crypto-Cash Back Card | +0.15% |

### How to qualify

1. Open or maintain a Diamond Elite Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Diamond Elite Account earnings.

---

<!-- source: documents/doc_savings_accounts_gold_account_001.json; id: doc_savings_accounts_gold_account_001 -->
## Gold Savings Account: Complete Guide

## Eligibility and balance requirements
- Maintain at least $10,000 to keep your account in good standing.
- If your end-of-day balance falls below $10,000, you may incur the monthly charge described below.

## APY and earnings
- Your account earns an APY of 5.5% on the balance you maintain.
- Interest accrues on eligible balances and is tied directly to the APY shown above.

## Fees
- Monthly maintenance: $10.00 (charged only if your balance drops below $10,000 during the statement period).
- Transfer fees: Yes for this account tier.

## Withdrawals
- You can make up to 20 withdrawals per month.
- Exceeding the monthly limit may result in transaction denials or delays until the next period resets.

## Transfers
- Internal transfer fees are Yes.
- You can initiate transfers from the Transfers section in online or mobile banking and confirm details before submitting.

## Quick reference
| Item | Detail |
| --- | --- |
| APY | 5.5% |
| Minimum balance | $10,000 |
| Monthly maintenance fee (if minimum not met) | $10.00 |
| Monthly withdrawal limit | 20 |
| Transfer fees | Yes |

---

<!-- source: documents/doc_savings_accounts_gold_account_002.json; id: doc_savings_accounts_gold_account_002 -->
## Gold Account at a glance

## Snapshot
- APY: 5.5%
- Minimum balance to maintain the account: $10,000
- Monthly withdrawal limit: 20
- Priority customer support: Yes

## Quick table
| Feature | Value |
| --- | --- |
| APY | 5.5% |
| Minimum balance | $10,000 |
| Monthly withdrawal limit | 20 |
| Priority support | Yes |

---

<!-- source: documents/doc_savings_accounts_gold_account_003.json; id: doc_savings_accounts_gold_account_003 -->
## Gold Account specifications and requirements

## Account requirements
- Opening deposit minimum: $5,000
- Ongoing minimum balance: $10,000

## Transaction and usage limits
- Monthly withdrawal limit: 20

## Interest characteristics
- Interest is compounded daily.

## Alerts and rebates
- Large balance alert threshold: $50,000
- ATM fee rebate cap per month: $30

## Summary table
| Specification | Value |
| --- | --- |
| Opening deposit minimum | $5,000 |
| Minimum balance | $10,000 |
| Monthly withdrawal limit | 20 |
| Interest compounding | daily |
| Large balance alert threshold | $50,000 |
| ATM fee rebate per month | $30 |

---

<!-- source: documents/doc_savings_accounts_gold_account_004.json; id: doc_savings_accounts_gold_account_004 -->
## Gold Account: High-yield savings explained

## How your yield works
- Your Gold Account earns an APY of 5.5%.
- Interest compounds daily, so your daily accrued interest is based on your current balance each day.

## What this means for you
- With daily compounding, your balance can grow faster than with less frequent compounding schedules.
- Keeping funds in the account consistently helps maximize earnings at the 5.5% APY.

## Practical tips
- Avoid unnecessary balance fluctuations to benefit from daily accrual.
- Review your statements to see interest accruing at the 5.5% APY.

---

<!-- source: documents/doc_savings_accounts_gold_account_005.json; id: doc_savings_accounts_gold_account_005 -->
## Gold Account: No-transfer-fee advantage

## What you save
- Transfer fees are Yes for this account tier, reducing the cost of moving funds.

## Speed and convenience
- Instant transfers are Yes, allowing you to reposition cash quickly when timing matters.

## When this helps most
- Rebalancing between eligible accounts without added cost.
- Moving funds to cover time-sensitive payments faster due to Yes capability.

## Tips
- Confirm details before sending; even with Yes fees, some third parties may impose their own charges outside the bank's control.
- Use Yes availability to avoid timing gaps between accounts you manage.

---

<!-- source: documents/doc_savings_accounts_gold_account_006.json; id: doc_savings_accounts_gold_account_006 -->
## Gold Account: Transferring funds between accounts instantly

## Availability
- Instant transfers are Yes.
- Transfer fees for this account tier are Yes.

## How to transfer instantly
1. Open the Transfers section in online or mobile banking.
2. Select the source Gold Account and the destination account.
3. Enter the amount and review the confirmation screen.
4. Submit the transfer and verify the completion status.

## Best practices
- Double-check the destination account to ensure funds post where intended.
- Save frequent recipients to speed up future Yes transfers.
- Even with Yes fees, always review the transfer summary before confirming.

---

<!-- source: documents/doc_savings_accounts_gold_account_007.json; id: doc_savings_accounts_gold_account_007 -->
## Troubleshooting: transfer delays

## Check instant transfer status
- Instant transfers are Yes. If a transfer is not posting as expected, review the steps below.

## Common causes
- Temporary maintenance windows that pause posting.
- Security reviews triggered by unusual activity.
- Connectivity issues during submission that interrupted confirmation.
- Incorrect destination details causing manual review.

## What you can do
- Refresh the activity feed and confirm the transaction status.
- Verify account details and re-submit the transfer if it does not appear.
- Wait a short period and try again if there is a maintenance banner.
- Contact support with the date, amount, and reference ID if the transfer remains pending.

## Prevent future delays
- Save trusted recipients to reduce keying errors.
- Submit transfers during regular processing hours to minimize review queues.

---

<!-- source: documents/doc_savings_accounts_gold_account_008.json; id: doc_savings_accounts_gold_account_008 -->
## Why was I charged a transfer fee on my Gold Account?

## Expected fee policy
- Transfer fees for this account tier are Yes. If you see a fee, use the checks below to identify the source.

## Possible reasons you see a fee
- A third-party or external network imposed its own fee that is separate from the bank's policy.
- A transfer type outside standard coverage was used, and a non-bank party charged for processing.
- The transfer was re-routed or corrected by an external institution, adding a separate charge.

## How to verify and resolve
1. Review the transaction details in your activity feed to identify the fee originator.
2. Check your transfer confirmation to confirm fee status at submission.
3. If the fee appears inconsistent with Yes, contact support and provide the transaction date, amount, and any reference ID.

## Preventing future issues
- Confirm transfer type and any third-party terms before submitting.
- Keep documentation (screenshots or confirmations) that show the fee treatment at the time of transfer.

---

<!-- source: documents/doc_savings_accounts_gold_account_009.json; id: doc_savings_accounts_gold_account_009 -->
## Why don't I qualify for the highest interest rate?

## Qualification checkpoints
- Ensure your balance meets or exceeds the minimum of $10,000. Falling below this amount can affect your eligibility for the highest rate.
- The Gold Account APY is 5.5%. If your account is not showing this rate, use the steps below.

## Steps to resolve
1. Review recent balances to confirm whether any day dropped below $10,000.
2. Bring your balance back to at least $10,000.
3. Monitor your statement and account details to verify that the 5.5% rate is displayed after you meet the requirement.

## Tips
- Set balance alerts to help you maintain at least $10,000.
- Avoid large end-of-day withdrawals that could drop you below the threshold.

---

<!-- source: documents/doc_savings_accounts_gold_account_010.json; id: doc_savings_accounts_gold_account_010 -->
## Gold Account: How is interest calculated and when is it paid?

## How interest is calculated
- Your APY is 5.5%.
- Interest compounds daily, meaning each day’s accrual is based on your current balance and previously accrued interest.

## When interest is credited
- Interest is credited monthly. You will see the credit as a separate line item on your statement.

## What to expect
- If your balance fluctuates, your daily accrual will adjust accordingly due to daily compounding.
- After the close of each monthly cycle, the total accrued interest posts to your account.

---

<!-- source: documents/doc_savings_accounts_gold_account_011.json; id: doc_savings_accounts_gold_account_011 -->
## Gold Account: Mobile banking and deposit limits

## Mobile check deposit
- Daily mobile deposit limit: $10,000.

### Tips for successful deposits
- Endorse checks clearly and capture images in good lighting.
- Keep the original check until the deposit shows as completed.

## Transfers from mobile
- Maximum daily transfer amount out: $25,000.

### Manage your limits
- Check your remaining daily capacity in the Transfers screen before submitting large amounts.
- If you approach $10,000 in mobile deposits or $25,000 in transfers, wait until the next day for additional activity.

---

<!-- source: documents/doc_savings_accounts_gold_account_012.json; id: doc_savings_accounts_gold_account_012 -->
## Gold Account: Transferring funds to external banks

## Processing timeline
- External transfers typically complete in 1 business day.

## Limits and fees
- Maximum daily transfer amount out: $25,000.
- Transfer fees for this account tier are Yes. Some external institutions may charge their own fees separately.

## How to transfer to an external bank
1. Add and verify your external bank account in the Transfers section.
2. Choose your Gold Account as the source and the external account as the destination.
3. Enter the amount (up to $25,000 per day) and submit.
4. Monitor the transfer status; funds typically arrive in 1 business day.

## Best practices
- Initiate transfers earlier in the day to align with external bank cutoffs.
- Verify recipient details to avoid corrections that can extend timing.

---

<!-- source: documents/doc_savings_accounts_gold_account_013.json; id: doc_savings_accounts_gold_account_013 -->
## Gold Account: Gold Rewards Card holder benefits

## Overview

Gold Account holders who also have a Gold Rewards Card receive exclusive benefits that make the account more accessible. The standard minimum balance requirement of $10,000 is reduced to $5,000 for Gold Rewards Card holders. Additionally, you receive a 0.025% relationship bonus APY on top of the base 5.5% rate. Combined with the existing 30 ATM fee rebates and 20 monthly withdrawals, Gold Rewards Card holders enjoy a premium savings experience with lower balance requirements.

## Benefits summary for Gold Rewards Card holders

- Reduced minimum balance: $5,000 (down from $10,000)
- Relationship bonus APY: 0.025% on top of the base 5.5%
- ATM fee rebates: Up to $30 per month
- Monthly withdrawals: Up to 20 per month

### Quick reference

| Benefit | Gold Rewards Card holder value |
|---|---|
| Minimum balance requirement | $5,000 (standard: $10,000) |
| APY rate | 5.5% + 0.025% |
| ATM fee rebates (monthly max) | $30 |
| Monthly withdrawal limit | 20 |

## Reduced minimum balance

- If you hold a Gold Rewards Card, your required minimum balance to maintain the Gold Account is automatically reduced to $5,000.
- The standard minimum balance for the Gold Account remains $10,000, but the override applies as long as your Gold Rewards Card is active and associated with your account.

Example:
- Without the card: Minimum balance requirement is $10,000.
- With the card: Minimum balance requirement is $5,000.

## Relationship bonus APY

- Your Gold Account earns the base 5.5% APY.
- As a Gold Rewards Card holder, you receive an additional 0.025% relationship bonus APY on top of the base rate.

Example:
- Base APY: 5.5%
- Relationship bonus APY: +0.025%
- Total APY with the bonus: 6.0%

Notes:
- The relationship bonus is additive to the base rate; it is not a multiplier.
- The bonus applies while your Gold Rewards Card remains active and associated with your Gold Account.

## ATM fee rebates and monthly withdrawals

- You continue to receive up to $30 in ATM fee rebates each month.
- You are allowed up to 20 withdrawals per month.

## How to confirm your benefits are active

- Check your account details to verify:
  - The minimum balance requirement displays as $5,000.
  - The APY displays as 5.5% plus a 0.025% relationship bonus.
  - Your monthly limits show up to $30 in ATM fee rebates and up to 20 withdrawals.

---

<!-- source: documents/doc_savings_accounts_gold_account_014.json; id: doc_savings_accounts_gold_account_014 -->
## Gold Account: Credit Card APY Bonuses

## Credit card APY bonuses for Gold Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Gold Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0.15% |
| Silver Rewards Card | +0.2% |
| Gold Rewards Card | +0.025% |
| Platinum Rewards Card | +0.15% |
| Diamond Elite Card | +0.3% |
| EcoCard | +0.6% |
| Green Rewards Card | +0.35% |
| Crypto-Cash Back Card | +0% |

### Additional Gold Rewards Card benefits

Gold Rewards Card holders receive an additional benefit: the minimum balance requirement is reduced from $10,000 to $5,000.

### How to qualify

1. Open or maintain a Gold Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Gold Account earnings.

---

<!-- source: documents/doc_savings_accounts_gold_plus_account_001.json; id: doc_savings_accounts_gold_plus_account_001 -->
## Gold Plus Account specifications and requirements

## Key specifications

| Item | Value |
|---|---|
| Opening deposit minimum | $10,000 |
| Minimum balance to maintain | $25,000 |
| Interest compounding frequency | daily |
| Automatic investment sweep threshold | $50,000 |
| Monthly withdrawal limit | 25 withdrawals |

## Requirements to open and maintain

- Fund the account with at least $10,000 at opening.
- Maintain a balance of at least $25,000 to keep account benefits active.
- When your end-of-day available balance exceeds $50,000, excess funds may be moved automatically to your linked investment account according to sweep settings.
- Plan cash flows so you do not exceed 25 withdrawals in a month.
- Interest accrues daily; keeping funds on deposit helps you benefit from compounding.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_002.json; id: doc_savings_accounts_gold_plus_account_002 -->
## Gold Plus: Differences from Gold Account

## What is different from Gold

- APY: 6.0% percent on eligible balances in this tier.
- Automatic investment sweep: Yes and designed to move surplus funds to investments when available.
- Quarterly financial reviews: Yes with a dedicated specialist.
- Priority support tier: enhanced for faster routing and resolution.

### Practical impact

- Higher yield potential through an APY of 6.0% percent.
- Automated surplus allocation when Yes is active, reducing idle cash.
- Structured check-ins via Yes to help you fine-tune your approach.
- Elevated service experience under the enhanced support level.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_003.json; id: doc_savings_accounts_gold_plus_account_003 -->
## Gold Plus: Investment sweep feature explained

## Availability and threshold

- Feature availability: Yes
- Sweep threshold: $50,000

### How sweeps work

- When your available balance exceeds $50,000 at evaluation, the amount above that level is automatically moved to your linked investment account.
- If your available balance is at or below $50,000, no sweep occurs.
- You can review and manage sweep settings in the app to align with your investment preferences.

### Guidance and reviews

- You have access to periodic sessions to discuss allocation and sweep behavior: Yes.
- Use these sessions to confirm the threshold of $50,000 still fits your liquidity needs.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_004.json; id: doc_savings_accounts_gold_plus_account_004 -->
## Gold Plus: Exclusive perks and features

## Brokerage commission discount

- Enjoy a 25% percent discount on Rho-Bank brokerage trading commissions.

## Digital asset access

- Cryptocurrency trading access: Yes

## Family benefits

- Link up to 4 family member accounts for shared benefits within your household.

### How to activate these perks

- Enable brokerage perks from your investment dashboard after account verification.
- Confirm crypto access in your trading preferences if Yes is available to you.
- Add family members from your profile by submitting their account details, up to 4 linked accounts.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_005.json; id: doc_savings_accounts_gold_plus_account_005 -->
## FAQ: Gold Plus Account

### What APY do I earn on my balance?

You earn 6.0% percent APY on eligible balances in this account.

### What is the minimum balance to maintain the account?

The minimum balance requirement is $25,000. If your balance falls below this amount, a monthly maintenance fee of $15.00 may apply.

### Does the account include automatic investment sweeps?

Automatic investment sweep: Yes. When active, surplus funds can be moved to your linked investment account based on your settings.

### Do I receive a discount on stock trading commissions?

Yes. Eligible trades receive a 25% percent discount on Rho-Bank brokerage trading commissions.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_006.json; id: doc_savings_accounts_gold_plus_account_006 -->
## Gold Plus Account: How is interest calculated and when is it paid?

## Interest calculation method

- Your APY is 6.0% percent.
- Interest compounds daily on eligible balances.

## Interest payment schedule

- Accrued interest is credited monthly.

## Tips

- Keeping funds on deposit allows you to benefit from daily compounding.
- Posting times may vary by transaction type; interest accrual follows the compounding schedule noted above.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_007.json; id: doc_savings_accounts_gold_plus_account_007 -->
## Gold Plus Account: Mobile banking and deposit limits

## Mobile check deposit limits

- Daily mobile deposit limit: $25,000.

### Submitting a mobile deposit

- Use clear, well-lit images and ensure proper endorsement before submission.
- Retain your check until you see the deposit posted in your account activity.

## Transfers via mobile

- Maximum total you can transfer out per day: $50,000.
- Instant transfers between eligible accounts: Yes.

### Helpful tips

- If a mobile deposit or transfer approaches the daily limit, consider scheduling for a later date.
- Verify recipient details before confirming any transfer to avoid delays.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_008.json; id: doc_savings_accounts_gold_plus_account_008 -->
## Gold Plus Account: Transferring funds to external banks

## Processing timeline

- Standard external transfers typically complete within 1 business day(s), subject to submission time and verification.

## Limits

- You can transfer out up to $50,000 per day across external transfers.

## Fees

- Transfer fees for this account tier are waived: Yes.

## How to initiate an external transfer

- Add and verify your external bank within the transfer section of the app.
- Choose the external recipient, enter the amount (up to your daily limit of $50,000), and select the transfer date.
- Review details and confirm to submit. You can track progress on the transfer activity screen.


---

<!-- source: documents/doc_savings_accounts_gold_plus_account_009.json; id: doc_savings_accounts_gold_plus_account_009 -->
## Gold Plus Account: Credit Card APY Bonuses

## Credit card APY bonuses for Gold Plus Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Gold Plus Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0.15% |
| Silver Rewards Card | +0.1% |
| Gold Rewards Card | +0.35% |
| Platinum Rewards Card | +0.2% |
| Diamond Elite Card | +0.25% |
| EcoCard | +0.1% |
| Green Rewards Card | +0.05% |
| Crypto-Cash Back Card | +0.3% |

### How to qualify

1. Open or maintain a Gold Plus Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Gold Plus Account earnings.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_001.json; id: doc_savings_accounts_green_account_(savings)_001 -->
## Green Account (savings) specifications and requirements

## Key specifications

| Item | Value |
|---|---|
| Minimum opening deposit | $100 |
| Ongoing minimum balance | $500 |
| Maximum free withdrawals per month | 8 |
| Interest compounding frequency | daily |
| Paperless statements required | Yes |
| Debit card made from recycled ocean plastic | Yes |

### Requirements to open
- Fund the account with at least $100.
- Enroll in paperless statements, as indicated by Yes.

### Ongoing maintenance
- Keep your balance at or above $500.
- Plan withdrawals to stay within 8 each month.

### Interest handling
- Interest is compounded daily.

### Card materials
- Your debit card is made from recycled ocean plastic: Yes.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_002.json; id: doc_savings_accounts_green_account_(savings)_002 -->
## Green Account (savings): How your savings help the environment

## How your deposits create environmental impact

| Impact channel | How your account contributes |
|---|---|
| Carbon offsets from interest earnings | 10% of interest is directed to verified carbon offset programs |
| Renewable energy financing | 15% of deposits support renewable energy project financing |
| Reforestation | 2 trees are planted for every thousand dollars in average balance |
| Estimated carbon reduction | $0.50 tons of CO2 are offset annually for each ten thousand dollars in average balance |

### Tracking your impact
- You receive an environmental impact report monthly.
- Review your report to see carbon offsets, trees planted, and project funding attributed to your balance and interest.

### Ways to amplify your impact
- Maintain a higher average balance over time to increase reforestation and carbon offset metrics.
- Keep your account active and earning interest so the 10% allocation remains steady.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_003.json; id: doc_savings_accounts_green_account_(savings)_003 -->
## Green Account (savings): Pairing with EcoCard for bonus APY

## Bonus APY with eligible eco cards

### How the bonus works
- Your Green Account (savings) earns 4.0% on your balance.
- When you also hold an EcoCard, you receive an additional bonus of 0.5%.
- Your effective APY becomes 4.0% plus 0.5% while eligibility is maintained.

### Extra rewards at eco-certified merchants
- Eligible purchases at eco-certified merchants can earn an extra cashback bonus of 2.0% when using an EcoCard.

## Credit card APY bonuses
- Other Rho-Bank credit cards also provide APY bonuses on your Green Account (savings):
  - Bronze Rewards Card: +0%
  - Silver Rewards Card: +0.45%
  - Gold Rewards Card: +0%
  - Platinum Rewards Card: +0.35%
  - Diamond Elite Card: +0.6%
  - Green Rewards Card: +0.4%
  - Crypto-Cash Back Card: +0%

### Maintaining eligibility
- Keep your eligible card in good standing and ensure it remains linked to your Green Account (savings).
- If the card is closed or unlinked, the bonus of 0.5% and the extra cashback of 2.0% will not apply.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_004.json; id: doc_savings_accounts_green_account_(savings)_004 -->
## Green Account (savings): Why is paperless required?

## Overview
- Paperless statements are required for this account: Yes. This reduces paper consumption and aligns your savings activity with the account's sustainability objectives.

## How paperless supports transparency
- Your environmental impact report is delivered monthly, giving you regular visibility into outcomes tied to your balance and interest.
- Digital delivery eliminates printing and transport, further reducing environmental impact.

## Complementary sustainable materials
- Your debit card is produced from recycled ocean plastic: Yes. Choosing paperless complements this material choice by minimizing waste throughout your banking experience.

## Verifying your paperless status
- In online or mobile banking, confirm that statement delivery is set to paperless for this account.
- If you previously opted into paper delivery for other accounts, ensure this account remains configured for paperless.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_005.json; id: doc_savings_accounts_green_account_(savings)_005 -->
## FAQ: Green Account (savings)

## Frequently asked questions

### What APY does the Green Account (savings) earn?
- 4.0%

### Do I need to maintain a minimum balance?
- Yes. The minimum balance requirement is $500.

### Is there a monthly maintenance fee if I do not meet the minimum balance?
- $0.00

### Can I boost my APY by pairing with an EcoCard or Green Rewards Card?
- Yes. You can receive a bonus of 0.5%.

### Does Rho-Bank match donations to partner environmental charities?
- Yes. Rho-Bank matches at 50%.

### How do I confirm my rate and benefits?
- Review your account details in online or mobile banking to see your current APY of 4.0% and any applicable bonus of 0.5%.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_006.json; id: doc_savings_accounts_green_account_(savings)_006 -->
## Green Account (savings): How is interest calculated and when is it paid?

## Interest calculation
- Interest accrues based on your daily balance and is compounded daily.
- The APY reflects the effect of compounding and is set at 4.0%.

## Interest payment timing
- Accrued interest is credited monthly.

## Tips for earning the full yield
- Keep funds on deposit consistently so that daily compounding can work throughout each period.
- Avoid unnecessary transfers that might reduce your balance before interest is credited monthly.
- Monitor your account to ensure you remain eligible for the APY of 4.0%.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_007.json; id: doc_savings_accounts_green_account_(savings)_007 -->
## Green Account (savings): Mobile banking and deposit limits

## Mobile check deposit
- The daily limit for mobile check deposits into your Green Account (savings) is $3,000.
- If your intended deposit exceeds $3,000, submit deposits across multiple days or use an alternative deposit method.

## Outgoing transfers from mobile and online banking
- The maximum total amount you can transfer out per day is $5,000.
- If you anticipate larger transfers, plan ahead to stay within the daily cap of $5,000.

## Tips for smooth processing
- Endorse checks clearly and ensure images are legible before submission.
- Retain original checks until you see the funds available in your account.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_008.json; id: doc_savings_accounts_green_account_(savings)_008 -->
## Green Account (savings): Transferring funds to external banks

## Processing timeline
- External transfers generally complete in 2 business days.

## Daily transfer maximum
- You can transfer out up to $5,000 per day to linked external accounts.

## How to initiate a transfer
- Add and verify your external bank account in online banking.
- Choose the Green Account (savings) as the source, select the external destination, and enter the transfer amount within the daily limit of $5,000.
- Submit the transfer and monitor status until completion within 2 business days.

## Managing expectations
- Transfer processing can vary due to security reviews or receiving bank schedules. If a transfer exceeds $5,000, submit additional transfers on subsequent days or use an alternative method consistent with the daily limit.

---

<!-- source: documents/doc_savings_accounts_green_account_(savings)_009.json; id: doc_savings_accounts_green_account_(savings)_009 -->
## Green Account (savings): EcoCard holder exclusive benefits

## EcoCard holder benefits overview

Green Account (savings) holders who also have an EcoCard receive enhanced benefits that make eco-conscious banking even more rewarding. Your monthly withdrawal limit is increased by 7 additional free withdrawals, bringing your total to 8 + 7 = 15 withdrawals per month. You also receive 20 in ATM fee rebates monthly. Combined with the existing 0.5% bonus APY for EcoCard holders on top of the base 4.0% rate, this creates a comprehensive eco-friendly savings experience with maximum flexibility.

## What you get as an EcoCard holder

- Increased monthly free withdrawals: 8 + 7 = 15 total free withdrawals per month
- ATM fee rebates: up to $20 in rebates each month
- Rate boost: 0.5% bonus APY on top of the base 4.0% rate (example total: 4.75%)

## Increased free withdrawals

- Your free withdrawal allowance increases by 7 each month, for a total of 15 free withdrawals.
- Examples:
  - 10 withdrawals in a month: all 10 are free.
  - 15 withdrawals in a month: all 15 are free.
  - More than 15 withdrawals in a month: any withdrawals beyond 15 are not free.

## ATM fee rebates

- You receive up to $20 in ATM fee rebates each month.
- If total ATM operator fees in a month exceed $20, the excess amount is not rebated.
- Tip: Keep your receipts or review your statements to track how much of the $20 monthly cap you have used.

## Bonus APY for EcoCard holders

- Your Green Account earns the base 4.0% APY plus a 0.5% bonus when you hold an EcoCard.
- Example: 4.0% + 0.5% = 4.75% APY.

## Quick reference

- Total free withdrawals per month: 8 + 7 = 15
- Monthly ATM fee rebates: $20
- APY boost: 4.0% base + 0.5% bonus

---

<!-- source: documents/doc_savings_accounts_platinum_account_001.json; id: doc_savings_accounts_platinum_account_001 -->
## Platinum Savings Account: Complete Guide

## Balance requirements
- Maintain at least $50,000 to preserve Platinum benefits.
- If your balance dips below $50,000, a monthly maintenance fee of $25.00 may apply until you restore the required balance.

## Earnings
- Your account earns 6.5% APY on the balance you maintain.

## Withdrawals and transfers
- Monthly withdrawal limit: -1 (for Platinum, this indicates unlimited withdrawals).
- Domestic wire transfer fees waived: Yes.

### Tips for smooth transfers
- For time‑sensitive disbursements, consider a domestic wire since fees are waived and settlement is typically faster than standard external transfers.
- Always confirm recipient details before sending, as wires generally cannot be reversed.

## Concierge banking
- Dedicated personal banker available: Yes.
- How to use it:
  - Request tailored support for complex transactions or financial planning within your account's secure messaging.
  - Ask for proactive account check‑ins or portfolio reviews based on your preferences.

## Day‑to‑day management
- Set balance alerts so you stay above $50,000.
- If you anticipate a large withdrawal, consider timing additional deposits to maintain your required balance and avoid the $25.00 charge.

---

<!-- source: documents/doc_savings_accounts_platinum_account_002.json; id: doc_savings_accounts_platinum_account_002 -->
## Platinum Account at a glance

## Key figures
- APY: 6.5%
- Minimum balance to maintain account: $50,000
- Extended FDIC insurance available through partner banks: Yes

## Quick insights
- Maintain the required balance to retain Platinum benefits.
- If extended insurance is available to you, enrollments and allocations are coordinated for you after you opt in.

---

<!-- source: documents/doc_savings_accounts_platinum_account_003.json; id: doc_savings_accounts_platinum_account_003 -->
## Platinum Account specifications and requirements

## Required balances
- Opening deposit minimum: $25,000
- Ongoing minimum balance to maintain account benefits: $50,000

## Interest method
- Interest compounding frequency: daily

## International transfers
- Discount on international wire transfer fees: 38%

## How to meet and maintain requirements
- Fund at least $25,000 at account opening.
- Keep your ongoing balance at or above $50,000.
- If you expect outbound transfers or large purchases, plan ahead to maintain the required balance after those transactions.
- For international wires, the discount of 38% is applied automatically when eligible.

---

<!-- source: documents/doc_savings_accounts_platinum_account_004.json; id: doc_savings_accounts_platinum_account_004 -->
## Concierge banking services explained

## What you get
- Dedicated personal banker access: Yes

## How your dedicated banker supports you
- Coordinates complex transfers and multi‑party disbursements.
- Provides account optimization guidance tailored to your usage.
- Assists with documentation requests and high‑touch service needs.

## How to engage your banker
- Send a secure message from your account to request a consultation and describe your goal (for example, setting up recurring distributions or preparing for a large transaction).
- Ask for proactive check‑ins or periodic reviews; your banker can align outreach to your preferences.
- If you have an urgent request, flag the message accordingly so it is prioritized.

## Best practices
- Share timelines and context early to streamline execution.
- Keep beneficiary and recipient details current to prevent delays.
- Confirm instructions in writing within secure channels for clarity and record‑keeping.

---

<!-- source: documents/doc_savings_accounts_platinum_account_005.json; id: doc_savings_accounts_platinum_account_005 -->
## Extended FDIC insurance for high-balance accounts

## Availability
- Extended FDIC insurance through partner banks: Yes

## How it works when available
- Your funds may be allocated across a network of partner banks to increase your insured coverage.
- You will receive disclosures identifying the participating institutions and how allocations are handled.

## Enrolling and managing coverage
- Confirm that extended coverage is available to you and opt in via your account settings.
- Review and accept the program terms and disclosures before enrollment is completed.
- Keep your account profile and ownership details accurate so allocations and titling remain correct.

## Ongoing considerations
- If you request withdrawals or transfers, allocations will adjust automatically to reflect your new balance.
- You will see program information reflected in your statements or within your account’s disclosures.

---

<!-- source: documents/doc_savings_accounts_platinum_account_006.json; id: doc_savings_accounts_platinum_account_006 -->
## Why don't I qualify for Platinum Account benefits?

## Common reasons
- Your current balance is below the required minimum of $50,000.
- Recent transactions or pending debits temporarily reduced your end‑of‑day balance under $50,000.
- A scheduled transfer has not fully settled into your account yet, leaving the balance short of $50,000.

## What to do next
- Add funds to bring your balance back to at least $50,000.
- Review recent and pending activity to confirm the balance that counts toward qualification.
- Set up balance alerts so you’re notified before dropping below $50,000.

## When benefits resume
- Benefits typically resume once your balance is restored to $50,000 and remains at or above that level. If you believe you qualify but do not see benefits, contact support from within your account.

---

<!-- source: documents/doc_savings_accounts_platinum_account_007.json; id: doc_savings_accounts_platinum_account_007 -->
## Platinum Account: How is interest calculated and when is it paid?

## How your interest is calculated
- APY used for earnings: 6.5%
- Interest is compounded: daily
- We convert 6.5% into a daily rate and apply it to your end‑of‑day balance, then add the accrued interest back to your balance at each compounding interval.

## When you receive interest
- Interest is credited: monthly
- You will see a separate interest credit entry reflecting the total accrued amount for the period.

## Practical tips
- Keep funds in the account throughout the statement period to maximize accrual under daily compounding.
- Large mid‑period withdrawals reduce the balance that accrues at 6.5%, which can lower the interest you receive when it is credited monthly.

---

<!-- source: documents/doc_savings_accounts_platinum_account_008.json; id: doc_savings_accounts_platinum_account_008 -->
## Platinum Account: Mobile banking and deposit limits

## Mobile check deposit
- Daily mobile deposit limit: $50,000

### Tips for successful deposits
- Endorse the check and include any required restrictive language as prompted in the app.
- Capture clear, well‑lit images on a dark contrasting surface.
- Retain the paper check until it shows as deposited and available in your account.

## Transfers from mobile
- Maximum total amount you can transfer out per day: $100,000

### Best practices
- If you need to move more than $100,000 in a single day, plan across multiple days or use an eligible method supported for higher amounts.
- Verify recipient details before submitting; corrections after submission may require canceling and re‑initiating.

---

<!-- source: documents/doc_savings_accounts_platinum_account_009.json; id: doc_savings_accounts_platinum_account_009 -->
## Platinum Account: Same-day external transfers

## Processing timeline
- External transfer processing time: 0 business days
- Initiate transfers as early as possible on a business day to maximize the chance of same‑day completion.

## Amount limits
- Maximum total you can transfer out per day: $100,000

## Fees for wires
- Domestic wire transfer fees waived: Yes

## How to send a same‑day transfer
1. Add and verify the external destination account within your profile.
2. Start a new transfer, enter the amount (within the $100,000 daily limit), and select the fastest available method.
3. Review recipient and account details carefully and submit.
4. Monitor transfer status in your activity feed; you will see confirmation when the transfer is completed.

## Tips
- For time‑critical payments, consider a domestic wire if available to your recipient, as fees are waived and delivery is expedited compared to standard methods.
- Avoid initiating after typical processing windows to reduce the risk of next‑day completion.

---

<!-- source: documents/doc_savings_accounts_platinum_account_010.json; id: doc_savings_accounts_platinum_account_010 -->
## Platinum Account: Credit Card APY Bonuses

## Credit card APY bonuses for Platinum Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Platinum Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0% |
| Silver Rewards Card | +0% |
| Gold Rewards Card | +0.15% |
| Platinum Rewards Card | +0.25% |
| Diamond Elite Card | +0.35% |
| EcoCard | +0% |
| Green Rewards Card | +0% |
| Crypto-Cash Back Card | +0% |

### How to qualify

1. Open or maintain a Platinum Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Platinum Account earnings.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_001.json; id: doc_savings_accounts_platinum_plus_account_001 -->
## Platinum Plus Account specifications and requirements

## Opening requirements
- Initial deposit to open: $50,000

## Ongoing balance and activity
- Minimum balance to maintain the account: $100,000
- Monthly withdrawal limit: -1 (no cap on the number of withdrawals)

## Interest compounding
- Interest is compounded: daily

### Notes
- If your balance or activity changes, standard account terms apply based on these requirements.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_002.json; id: doc_savings_accounts_platinum_plus_account_002 -->
## Platinum Plus: Differences from Platinum Account

## What sets this tier apart
- Higher yield: 7.0% APY on balances
- Dedicated banker support: Yes
- VIP event access: Yes
- Complimentary wealth guidance: 4 hours of consultation per quarter

### Summary of enhancements
You receive elevated earnings with 7.0% APY, personalized service via Yes, invitations to select experiences with Yes, and expanded advisory time totaling 4 hours each quarter.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_003.json; id: doc_savings_accounts_platinum_plus_account_003 -->
## Platinum Plus: Wealth management services

## Complimentary consultations
- Receive 4 hours of wealth management consultations per quarter

## Advisory fee savings
- Enjoy a 30% discount on Rho-Bank investment advisory fees

## Coverage enhancement coordination
- Extended FDIC insurance through partner banks available: Yes

### How to use these services
- Schedule consultations through your banker to allocate your 4 hours efficiently.
- The 30% discount is applied to eligible advisory engagements.
- For extended coverage, your banker will coordinate placement across eligible institutions where Yes applies.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_004.json; id: doc_savings_accounts_platinum_plus_account_004 -->
## Platinum Plus: Exclusive perks and features

## Travel support
- Concierge travel services included: Yes

## Legal and legacy planning
- Complimentary estate planning consultations: 2 hours per year

## Tax advantages
- Discount on partner tax preparation: 20%

### How to access
- Use your banker as a single point of contact to engage travel concierge, book estate planning sessions within your 2 annual allotment, and apply the 20% discount with participating tax partners.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_005.json; id: doc_savings_accounts_platinum_plus_account_005 -->
## FAQ: Platinum Plus Account

## Frequently asked questions
- What APY do I earn on my balance?
  - You earn 7.0% APY.

- What minimum balance must I maintain?
  - The required minimum balance is $100,000.

- Is there a monthly maintenance fee if I don't meet the minimum balance?
  - The monthly maintenance fee is $50.00.

- Are wire transfer fees waived?
  - Wire transfer fees are waived: Yes.

- Does the account include concierge travel services?
  - Concierge travel services included: Yes.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_006.json; id: doc_savings_accounts_platinum_plus_account_006 -->
## Platinum Plus Account: How is interest calculated and when is it paid?

## How interest is calculated
- Your account accrues interest at 7.0% APY.
- Interest compounds daily, meaning each compounding period adds accrued interest to your balance for subsequent accrual.

## When interest is credited
- Interest is credited monthly.

### Practical considerations
- If the credit date falls on a non-business day, interest is typically reflected on the next business day within the monthly cycle.
- Compounding on a daily basis helps align earnings with daily balance fluctuations.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_007.json; id: doc_savings_accounts_platinum_plus_account_007 -->
## Platinum Plus Account: Mobile banking and deposit limits

## Mobile check deposit
- Daily mobile deposit limit: $75,000

## Transfers in mobile and online banking
- Maximum daily outbound transfers: $250,000

### Tips
- If you expect activity above $75,000 or $250,000, contact your banker in advance to discuss temporary limit reviews.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_008.json; id: doc_savings_accounts_platinum_plus_account_008 -->
## Platinum Plus Account: Same-day external transfers

## Processing timeline
- External transfers process in 0 business days (processed the same business day when submitted within standard cutoffs).

## Daily limits
- Maximum total you can send per day: $250,000

## Fees
- If you choose a wire for expedited delivery, wire transfer fees are Yes.

### Initiation guidance
- Submit transfers early in the business day for the best chance of same-day movement.
- Ensure recipient details are accurate to avoid delays that could extend beyond 0 business days.

---

<!-- source: documents/doc_savings_accounts_platinum_plus_account_009.json; id: doc_savings_accounts_platinum_plus_account_009 -->
## Platinum Plus Account: Credit Card APY Bonuses

## Credit card APY bonuses for Platinum Plus Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Platinum Plus Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0% |
| Silver Rewards Card | +0% |
| Gold Rewards Card | +0.1% |
| Platinum Rewards Card | +0.4% |
| Diamond Elite Card | +0.6% |
| EcoCard | +0.05% |
| Green Rewards Card | +0% |
| Crypto-Cash Back Card | +0.25% |

### How to qualify

1. Open or maintain a Platinum Plus Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Platinum Plus Account earnings.

---

<!-- source: documents/doc_savings_accounts_silver_account_001.json; id: doc_savings_accounts_silver_account_001 -->
## Silver Account specifications and requirements

## Key specifications

| Specification | Value |
| --- | --- |
| Minimum opening deposit | $500 |
| Ongoing minimum balance | $1,000 |
| Free withdrawals per statement cycle | 10 |
| Interest compounding | daily |
| Balance threshold for higher APY tier | $10,000 |

## Requirements to open and maintain
- Fund at least $500 when you open the account.
- Maintain at least $1,000 each statement cycle to meet account requirements and avoid monthly fees.
- Track your withdrawal activity; transactions beyond 10 in a cycle may incur an excess withdrawal fee as described in your account disclosures.
- To qualify for the higher APY tier, keep your balance at or above $10,000.
- Interest is compounded daily.

## Helpful tips
- Set up balance alerts to help you stay above $1,000 and, if desired, above $10,000.
- If you expect frequent withdrawals, consider spacing them to remain within 10 per cycle.

---

<!-- source: documents/doc_savings_accounts_silver_account_002.json; id: doc_savings_accounts_silver_account_002 -->
## Linking Silver Account with a Rho checking account

## What linking does
- When you link your Silver Account to a Rho-Bank checking account, your Silver APY receives an additional [[linked_checking_apy_bonus]].
- If you maintain multiple Rho-Bank products, you may also qualify for a relationship bonus of 0.025% that stacks on top of your base Silver APY.

## How to link your accounts
- From your Rho-Bank dashboard, open your Silver Account and choose the option to link a Rho checking account.
- Confirm both accounts are under the same ownership and tax ID.
- Complete the on-screen authorization to finalize the link; APY adjustments typically appear shortly after linking.

## Ongoing eligibility
- Keep both accounts open and in good standing. Unlinking the checking account can remove the [[linked_checking_apy_bonus]] and may affect your eligibility for the 0.025%.

---

<!-- source: documents/doc_savings_accounts_silver_account_003.json; id: doc_savings_accounts_silver_account_003 -->
## Interest-rate tiers explained

## Tier structure at a glance

| Balance tier | Balance range | APY |
| --- | --- | --- |
| Below threshold | Less than $10,000 | 2.5% |
| At or above threshold | At least $10,000 | 4.0% |

## How your rate is determined
- Each day, your ending balance is compared to $10,000. If it is below that amount, the applicable APY for that day is 2.5%. If it is at or above that amount, the applicable APY for that day is 4.0%.
- Interest accrues on your daily balance and is compounded daily.

## Tips for staying in the higher tier
- Use balance alerts to help keep your balance at or above $10,000.
- Avoid large same-day transfers out that might temporarily move you below $10,000.

---

<!-- source: documents/doc_savings_accounts_silver_account_004.json; id: doc_savings_accounts_silver_account_004 -->
## Why don't I qualify for Silver Account benefits?

## Common reasons you may not see expected benefits
- Balance below requirement: If your balance falls under $1,000, you may not meet the requirement to avoid the account's monthly maintenance fee and certain perks.
- Not meeting the higher-rate threshold: If your balance is below $10,000, you will not earn the higher APY tier.

## What to check
- Review recent activity for outgoing transfers or withdrawals that brought your balance below $1,000 or $10,000.
- Confirm pending transactions; holds or pending debits can temporarily reduce the balance used to evaluate benefits.

## How to regain eligibility
- Transfer funds to restore your balance to at least $1,000, and if you want the higher APY tier, to at least $10,000.
- Set up balance alerts so you are notified before dropping below these levels.

---

<!-- source: documents/doc_savings_accounts_silver_account_005.json; id: doc_savings_accounts_silver_account_005 -->
## FAQ: Silver Account

## Frequently asked questions

### What APY does the Silver Account pay?
- Your APY depends on your balance tier. The lower tier pays 2.5%, and the higher tier pays 4.0%.

### What minimum balance should I keep, and what happens if I don't meet it?
- Keep at least $1,000 in your account to meet the minimum balance requirement. If you do not meet this requirement for a statement cycle, a monthly maintenance fee of $5.00 applies.

### Is there a cost if I make too many withdrawals?
- Yes. If you exceed the monthly withdrawal limit for your account, an excess withdrawal fee of $2.00 applies to each additional withdrawal.

### Do I get a bonus for having multiple Rho-Bank products?
- Yes. Eligible customers receive a relationship APY bonus of 0.025% added to the base Silver APY.

### Do you rebate ATM fees?
- Yes. You can receive ATM fee rebates up to 15 each month.

---

<!-- source: documents/doc_savings_accounts_silver_account_006.json; id: doc_savings_accounts_silver_account_006 -->
## Silver Account: How is interest calculated and when is it paid?

## How interest is calculated
- Your applicable APY depends on your balance tier and may be either 2.5% or 4.0%.
- Interest accrues on your daily balance and is compounded daily. We calculate a daily periodic rate from your APY and apply it to the balance for each day of the cycle.

## When interest is paid
- Accrued interest is credited to your account monthly.

## Credit card APY bonuses
- Holding certain Rho-Bank credit cards provides bonus APY on your Silver Account:
  - Bronze Rewards Card: +0%
  - Silver Rewards Card: +0.1%
  - Gold Rewards Card: +0.5%
  - EcoCard: +2.2%
  - Green Rewards Card: +0%
  - Crypto-Cash Back Card: +0.5%

## Practical notes
- If your balance moves between tiers during a cycle, the applicable APY for each day is based on that day's balance. Interest for the cycle is the sum of each day's accrual.

---

<!-- source: documents/doc_savings_accounts_silver_account_007.json; id: doc_savings_accounts_silver_account_007 -->
## Silver Account: Mobile banking and deposit limits

## Mobile check deposit limits
- You can deposit up to $2,500 per calendar day using mobile check deposit.
- If you reach the daily limit, you can submit additional deposits on the next calendar day.

## Transfer limits from mobile and online
- Total outgoing transfers from your Silver Account through mobile or online channels are capped at $5,000 per day.
- Transfers that would exceed $5,000 will be declined; you can resubmit the remaining amount on a subsequent day.

## Managing your limits
- Use in-app notifications to monitor how much of your daily limits remain.
- If you consistently need higher limits, contact support to request a review. Approval is not guaranteed and may require additional verification.

---

<!-- source: documents/doc_savings_accounts_silver_account_008.json; id: doc_savings_accounts_silver_account_008 -->
## Silver Account: Transferring funds to external banks

## Processing times
- Standard transfers to external banks generally complete in 2 business days after submission. Actual timing depends on when you submit the request and receiving-bank processing.

## Amount limits
- Your total outgoing external transfers from the Silver Account are capped at $5,000 per day. Requests above this amount will be partially processed up to the limit or declined, depending on the channel.

## Fees and statements
- There is no monthly fee for paper statements; the amount is $0.00. If you need paper statements for transfer verification or recordkeeping, you can enable them in settings without affecting transfer processing.

## Tips for smooth transfers
- Ensure the external account details are accurate before submitting.
- Submit transfer requests earlier in the business day to reduce the chance of delays.
- Watch for in-app confirmations and email notifications indicating the transfer status.

---

<!-- source: documents/doc_savings_accounts_silver_account_009.json; id: doc_savings_accounts_silver_account_009 -->
## Silver Account: Platinum Rewards Card holder benefits

## Overview

Silver Account holders who also have a Platinum Rewards Card receive enhanced withdrawal privileges. Your monthly withdrawal limit is increased by 5 additional free withdrawals, bringing your total to 10 + 5 = 15 withdrawals per month. This benefit is automatically applied when both accounts are linked under the same customer profile. Combined with the existing 15 ATM fee rebates and 0.025% relationship bonus, Platinum Rewards Card holders get an elevated Silver Account experience.

## APY bonuses from credit cards
- Platinum Rewards Card: +0.2%
- Diamond Elite Card: +0.25%

## What you receive as a Platinum Rewards Card holder

- Additional free withdrawals: +5 per month on top of your standard 10 free withdrawals
- Total free withdrawals per month: 10 + 5 = 15
- ATM fee relief: Up to 15 in ATM fee rebates each month
- Earnings boost: An additional 0.025% relationship bonus added to your APY when eligible

## Activation and eligibility

- The enhanced withdrawal limit is automatically applied when your Silver Account and Platinum Rewards Card are linked under the same customer profile.
- The 0.025% relationship bonus and 15 ATM fee rebates apply in the same profile-linked setup.

### How to confirm your accounts are linked

1. Sign in to Rho-Bank Online Banking or the mobile app.
2. Open your customer profile and review your list of accounts and cards.
3. Verify that your Silver Account and Platinum Rewards Card appear under the same customer profile.
4. If you do not see both products under one profile, consolidate them to a single profile or contact us for assistance.

## Using your monthly withdrawal allowance

- Counting method: Any transaction classified as a withdrawal under your Silver Account terms counts toward your monthly total of 15 free withdrawals.
- Cycle timing: Your free withdrawal count resets at the start of each monthly statement cycle.
- Beyond the limit: Transactions above your free monthly total may be subject to standard Silver Account withdrawal charges.

Example:
- You make 12 withdrawals in a month: all 12 are free.
- You make 15 withdrawals in a month: all 15 are free.
- You make 16 withdrawals in a month: the first 15 are free; the 16th may incur standard charges.

## ATM fee rebates

- You are eligible for up to 15 in ATM fee rebates each month.
- Rebates apply after ATM fees post to your Silver Account; check your transaction history for the corresponding credit within the same month.

## Relationship bonus APY

- When your Silver Account and Platinum Rewards Card are linked under the same customer profile, an additional 0.025% is added to your APY as a relationship bonus.
- The relationship bonus is reflected in your APY while eligibility is maintained.

## Troubleshooting and tips

- If you do not see the extra withdrawals or 0.025% reflected, confirm both products are under the same customer profile.
- Check that you are within the current monthly statement cycle for the added withdrawals to apply.
- Review your transaction history to verify ATM fee charges and corresponding rebates up to 15 for the month.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_001.json; id: doc_savings_accounts_silver_plus_account_001 -->
## Silver Plus Account specifications and requirements

## Account parameters

| Item | Detail |
|---|---|
| Minimum opening deposit | $1,000 |
| Ongoing minimum balance | $2,500 |
| Interest compounding | daily |
| Tier 2 balance threshold | $15,000 |
| Free withdrawals per month | 15 |

### Opening and maintaining your account
- Fund your new account with at least $1,000 to open it.
- Keep your balance at or above $2,500 to meet the ongoing requirement.

### Interest structure
- Interest is compounded daily to help maximize earnings.
- Balances at or above $15,000 qualify for Tier 2 interest; lower balances earn the Tier 1 rate.

### Withdrawal access
- You have up to 15 free withdrawals each month.
- Transactions beyond this free limit may be subject to an excess withdrawal fee per our fee schedule.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_002.json; id: doc_savings_accounts_silver_plus_account_002 -->
## Silver Plus: Differences from Silver Account

## What changes with Silver Plus

### Tiered APY
- Silver Plus offers tiered APY with two levels:
  - Tier 1 APY: 3.0% for balances below the Tier 2 threshold.
  - Tier 2 APY: 4.5% for balances at or above the Tier 2 threshold.

### Withdrawal flexibility
- Increased access with up to 15 free withdrawals per month.

### ATM fee support
- Receive ATM fee rebates up to 25 each month.

### Statement delivery
- Paper statements are available for Silver Plus Account holders.
- The monthly paper statement fee is $0.00. You can enable paper statements in your account settings.
- Paperless statements are NOT required for this account (unlike Green Account (savings) which requires paperless).

### Relationship benefits
- Earn an additional relationship APY bonus of 0.025% when you qualify under the relationship criteria.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_003.json; id: doc_savings_accounts_silver_plus_account_003 -->
## Silver Plus: ATM fee rebate program

## Monthly rebate allowance
- You are eligible for ATM fee rebates up to 25 per month.

### How rebates apply
- Rebates are intended to offset ATM operator surcharges incurred on eligible ATM cash withdrawals.
- Once your monthly rebate total reaches 25, additional ATM fees will not be rebated for that month.

### Important distinctions
- The ATM fee rebates are separate from any excess withdrawal charges. If you exceed your monthly free withdrawal limit, an excess withdrawal fee of $1.00 per additional withdrawal may apply.

### Tips for maximizing rebates
- Use ATMs as needed and track your cumulative rebates so you stay within the 25 monthly allowance.
- Keep your withdrawal count in mind to avoid the separate excess withdrawal fee of $1.00 when you pass the free limit.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_004.json; id: doc_savings_accounts_silver_plus_account_004 -->
## Silver Plus: Exclusive perks and features

## Included perks

| Feature | Availability/Benefit |
|---|---|
| Built-in savings goals tracking | Yes |
| Automatic round-up savings on linked debit purchases | Yes |
| Direct deposit APY bonus | 0.25% |

### Savings goals tracking
- Use the integrated goals tool to set targets, monitor progress, and visualize how contributions accelerate over time. The feature is enabled: Yes.

### Automatic round-up savings
- When enabled, your linked debit card purchases are rounded up and the difference is moved to your savings automatically: Yes. This helps you make steady micro-contributions without manual transfers.

### Direct deposit APY bonus
- Set up direct deposit to receive an additional APY boost of 0.25%. The bonus is added on top of your base APY tier when direct deposit is active.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_005.json; id: doc_savings_accounts_silver_plus_account_005 -->
## FAQ: Silver Plus Account

## Frequently asked questions

### What APY can I earn?
- The account offers tiered APY:
  - Tier 1: 3.0%
  - Tier 2: 4.5%

### Is there a minimum balance requirement?
- Yes. You should maintain a balance of at least $2,500.

### What happens if I fall below the minimum balance?
- A monthly maintenance fee of $8.00 may be charged if your balance is below $2,500.

### Does this account include savings goals tracking?
- Yes. Built-in savings goals tracking is available: Yes.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_006.json; id: doc_savings_accounts_silver_plus_account_006 -->
## Silver Plus Account: How is interest calculated and when is it paid?

## How your interest works

### Compounding methodology
- Interest is compounded daily, allowing earnings to be calculated frequently based on your daily balance.

### APY tiers
- Your APY depends on your balance tier:
  - Tier 1 APY: 3.0%
  - Tier 2 APY: 4.5%

### Direct deposit bonus
- If you set up direct deposit, your APY increases by an additional 0.25% on top of the base tier for the period in which direct deposit is active.

### Interest crediting schedule
- Accrued interest is credited to your account monthly.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_007.json; id: doc_savings_accounts_silver_plus_account_007 -->
## Silver Plus Account: Mobile banking and deposit limits

## Mobile deposit limits
- You can deposit checks through the mobile app up to a daily total of $5,000. If your deposit total for the day reaches $5,000, additional mobile deposits will need to wait until the next day.

## Transfers via mobile and online banking
- Outbound transfers are limited to a maximum of $10,000 per day. If you schedule multiple transfers in one day, their combined total cannot exceed $10,000.

## Helpful features in the app
- Automatic round-up savings is supported: Yes. Enable it on your linked debit card to move spare change into savings with each purchase.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_008.json; id: doc_savings_accounts_silver_plus_account_008 -->
## Silver Plus Account: Transferring funds to external banks

## Processing timeline
- Standard external transfers typically complete in 2 business days. Initiation day and bank holidays may affect the completion date.

## Transfer limits
- You can transfer out up to $10,000 per day to linked external accounts. If you submit multiple transfers in the same day, their combined total cannot exceed $10,000.

## Fees and statements
- There is no monthly fee for paper statements; the amount is $0.00. If you need paper statements for transfer verification or recordkeeping, you can enable them in settings without affecting transfer processing.

## Best practices
- Initiate transfers in advance of when funds are needed to account for the 2-day processing window.
- If you plan a large payment, verify that it fits within the daily cap of $10,000.

---

<!-- source: documents/doc_savings_accounts_silver_plus_account_009.json; id: doc_savings_accounts_silver_plus_account_009 -->
## Silver Plus Account: Credit Card APY Bonuses

## Credit card APY bonuses for Silver Plus Account holders

Holding certain Rho-Bank credit cards provides bonus APY on your Silver Plus Account balance. These bonuses are automatically applied when you hold both the credit card and savings account under the same customer profile.

### Available credit card APY bonuses

| Credit Card | APY Bonus |
|---|---|
| Bronze Rewards Card | +0.15% |
| Silver Rewards Card | +0.15% |
| Gold Rewards Card | +0.2% |
| Platinum Rewards Card | +0.15% |
| Diamond Elite Card | +0.4% |
| EcoCard | +0.45% |
| Green Rewards Card | +0.1% |
| Crypto-Cash Back Card | +0% |

### How to qualify

1. Open or maintain a Silver Plus Account.
2. Hold an eligible Rho-Bank credit card under the same customer profile.
3. The APY bonus is automatically applied to your Silver Plus Account earnings.