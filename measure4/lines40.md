# 40 Expected lines to judge

## R01
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-EXP-018: Double click on Export
- Expected: No duplicate or corrupt downloads, or the second click is ignored while the first export is in progress [OQ-8].
- Open question the line points to: OQ-8 Is the export synchronous or asynchronous (for example emailed or a background job)? Can several exports run at once for one user?

## R02
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-REG-110: Two-digit year handling
- Expected: Rejected as ambiguous, or interpreted per a documented rule. Must not create an account for someone born in 2010 by treating "10" as 1910. (*)

## R03
- Requirement: The product search runs only when the user has typed at least 3 characters. Results are shown in order of relevance.
- Test case: TC09-01 – Search runs at exactly 3 characters (boundary)
- Expected: A search request is executed once the 3rd character is entered; results matching "lap" are displayed.

## R04
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-EXP-017: Server or network failure during export
- Expected: A clear error message is shown. No partial or corrupt file is presented as successful. The user can retry.

## R05
- Requirement: At checkout a customer can enter one discount code. A valid code gives 10% off orders of 50 EUR or more. Codes expire at 23:59 on their end date. Codes are not case-sensitive.
- Test case: TC-18: Code expires between applying and placing the order
- Expected: Validity is re-checked at order placement. Behaviour per Q2.
- Open question the line points to: 2. Which time zone defines "23:59"? Is the code valid through 23:59:00, through 23:59:59, or through the end of the day? Is the end date inclusive? The wording "expire at 23:59" suggests a cut-off at the start or end of that minute, which is ambiguous.

## R06
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-02: Export with a single active filter
- Expected: CSV contains exactly those 40 customers. No non-matching customers are present.

## R07
- Requirement: Users can upload a profile picture. Allowed formats are JPG and PNG. The maximum file size is 5 MB. After upload the picture is shown on the profile page.
- Test case: TC03-P01: Upload a valid JPG within the size limit
- Expected: Upload succeeds with no error message. The uploaded picture is shown on the profile page.

## R08
- Requirement: The product search runs only when the user has typed at least 3 characters. Results are shown in order of relevance.
- Test case: TC09-P05
- Expected: No search at 2 characters; search executes upon the third character.

## R09
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-010: Date of birth left empty
- Expected: Rejected, no account created. The date of birth field is flagged as required.

## R10
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-01: Export with no filters, small list
- Expected: A CSV file is produced containing all 50 customers, one row per customer. Row count matches the list.

## R11
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-REG-101: Underage user (clearly under 18) is rejected
- Expected: Account is NOT created. A clear message explains that users must be 18 or older. No user record, no confirmation email.

## R12
- Requirement: The product search runs only when the user has typed at least 3 characters. Results are shown in order of relevance.
- Test case: TC09-06 – No search with 1 character
- Expected: No search request is sent; no results are shown. UI feedback TBC.

## R13
- Requirement: Shipping costs 15 EUR. Orders of 100 EUR or more ship for free within the country.
- Test case: TC-NEG-05: Tampering with shipping cost through the API
- Expected: Server recalculates shipping and ignores the client value (15.00 EUR charged), or rejects the request.

## R14
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-15 - Server-side enforcement (bypass the UI)
- Expected: API returns a validation error (4xx). No account is created.

## R15
- Requirement: Shipping costs 15 EUR. Orders of 100 EUR or more ship for free within the country.
- Test case: TC13-20 · Negative or zero item quantities/prices
- Expected: Request rejected with a validation error; shipping not computed from invalid data.

## R16
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-N09 · Only From filled in
- Expected: Behaviour per Q2 (not specified). Whatever happens, there is no server error and no unhandled exception.
- Open question the line points to: 2. What happens when only one date is filled in? Is From alone "from this date onward"? Is To alone "up to this date"? Or are both required?

## R17
- Requirement: The product search runs only when the user has typed at least 3 characters. Results are shown in order of relevance.
- Test case: TC-03 - Results ordered by relevance
- Expected: Results are listed from most to least relevant (A before B before C). Order is not alphabetical, by price or by date unless that equals relevance.

## R18
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-N08 · Wrong date format
- Expected: Rejected, or interpreted exactly as documented (see Q5). It is never silently interpreted as a different date.
- Open question the line points to: 5. What is the date field format and locale? Are typed input and picker both supported? What format applies (DD.MM.YYYY, MM/DD/YYYY or ISO)? How is invalid text such as "31/02/2025" handled?

## R19
- Requirement: Shipping costs 15 EUR. Orders of 100 EUR or more ship for free within the country.
- Test case: TC13-09 · Crossing threshold by adding an item
- Expected: Subtotal 100.00 EUR; shipping changes from 15.00 EUR to free immediately, total recalculated to 100.00 EUR.

## R20
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC08-11 - Under-18 rejection does not create a partial account
- Expected: No user record, no pending registration, and no verification email is sent.

## R21
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-REG-301: Error message wording and accessibility
- Expected: The message is clear, associated with the DOB field, announced to assistive technology, and does not disclose internal details. Exact wording to be confirmed (Q8).
- Open question the line points to: 8. Q8: What are the exact required error messages, and are they to be localised? Different messages for underage, invalid date, future date, missing date?

## R22
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-N08 · Invalid range sent directly to the API/URL
- Expected: Server validates too: request rejected with a client error (not 500), no data of the invalid range returned. The rule must not be enforced only in the UI.

## R23
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-01 - Adult user registers successfully
- Expected: Account is created. User gets the normal success flow. DOB is stored.

## R24
- Requirement: Shipping costs 15 EUR. Orders of 100 EUR or more ship for free within the country.
- Test case: TC-NEG-02: Empty cart
- Expected: No shipping cost shown; checkout is not possible (no 15.00 EUR charge on an empty order).

## R25
- Requirement: Users can upload a profile picture. Allowed formats are JPG and PNG. The maximum file size is 5 MB. After upload the picture is shown on the profile page.
- Test case: TC03-P04: Replacing an existing profile picture
- Expected: The new picture is shown. The old picture is no longer shown.

## R26
- Requirement: At checkout a customer can enter one discount code. A valid code gives 10% off orders of 50 EUR or more. Codes expire at 23:59 on their end date. Codes are not case-sensitive.
- Test case: TC-B02 · Order just below threshold
- Expected: Rejected with a message that the minimum order is 50 EUR. No discount.

## R27
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC-018: Born on Feb 29, 18th birthday on a non-leap year
- Expected: Result per OQ-4, because the requirement does not say whether the user is 18 on Feb 28 or Mar 1. Record actual behaviour on both days. Both must be consistent with the stated rule.
- Open question the line points to: 4. OQ-4: For users born on Feb 29, on which date do they turn 18 in a non-leap year (Feb 28 or Mar 1)?

## R28
- Requirement: The product search runs only when the user has typed at least 3 characters. Results are shown in order of relevance.
- Test case: TC09-03 - Results are ordered by relevance (exact match first)
- Expected: "Wireless Mouse" (the product whose name best matches the query) is listed before "Mouse Pad Wireless XL". Results are not in alphabetical or price order.

## R29
- Requirement: A patient can cancel an appointment online free of charge up to 24 hours before its start time. Later cancellations must be made by phone.
- Test case: TC-001 - Cancel well before the cutoff
- Expected: Cancellation succeeds. Status becomes "Cancelled". No fee is charged. The slot is released. A confirmation is shown (and sent, if notifications exist, see Q9).
- Open question the line points to: 9. What notifications (email/SMS) are sent on cancellation, to whom, and what is audited?

## R30
- Requirement: Shipping costs 15 EUR. Orders of 100 EUR or more ship for free within the country.
- Test case: TC-BND-05: Threshold reached by multiple items (e.g. 3 x 33.34 EUR = 100.02 EUR)
- Expected: Free shipping. No rounding error changes the result.

## R31
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC08-05: Child under 13 is rejected
- Expected: Account is not created. Age error is shown. Same outcome as TC08-04.

## R32
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-18: Unauthenticated or expired session
- Expected: User is prompted to re-authenticate. No file is delivered. No data leakage.

## R33
- Requirement: To register, a user enters a date of birth. Only users aged 18 or older can create an account.
- Test case: TC08-18: Age gate is enforced server-side, not only in the UI
- Expected: The request is rejected with an age-related error. No account is created. (Assumes the age check is required on the server. See OQ-2.)
- Open question the line points to: OQ-2 (enforcement point): Is the age check required server-side, client-side, or both? Should the server re-check even if the client already validated? This affects TC08-18.

## R34
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-10: 10,001 matching rows
- Expected: Behaviour is defined by the product owner (see OQ-1). The export must not silently produce a file that looks complete while omitting a row. The user must be told either that the export was blocked or that it was truncated.
- Open question the line points to: 1. Over-limit behaviour (OQ-1). What should happen when more than 10,000 rows match? Options: block the export with a message, truncate to the first 10,000 with a warning, or offer to refine the filters. Which rows are kept when truncating, and in what order?

## R35
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-P11 · Filter only shows the user's own orders
- Expected: Only U1's orders are listed.

## R36
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-P07 · Change an applied filter
- Expected: List refreshes and now shows 2026-01-10 to 2026-01-25.

## R37
- Requirement: A patient can cancel an appointment online free of charge up to 24 hours before its start time. Later cancellations must be made by phone.
- Test case: TC-22: Messaging and discoverability of the rule
- Expected: (a) Cancel is offered and states it is free; (b) the user is clearly told to call, with the phone number visible.

## R38
- Requirement: On the orders page a user can filter orders by a date range (From, To). Both dates are included. The range cannot be longer than 31 days. To cannot be earlier than From.
- Test case: TC-04 · Single-day range (From = To)
- Expected: Only 7 March orders are shown; no error.

## R39
- Requirement: Users can upload a profile picture. Allowed formats are JPG and PNG. The maximum file size is 5 MB. After upload the picture is shown on the profile page.
- Test case: TC03-04 - Replace an existing profile picture
- Expected: Picture B is shown. Picture A is no longer shown anywhere on the profile page.

## R40
- Requirement: A user can export the current list of customers to a CSV file. The export contains only the rows that match the active filters. The maximum export size is 10,000 rows.
- Test case: TC-13: Filter takes the result from above the limit to within it
- Expected: The filtered export succeeds with 9,500 rows. The limit applies to the filtered count and not to the total number of customers.
