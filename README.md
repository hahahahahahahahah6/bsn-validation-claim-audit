# Dutch personal identifier claim audit

This offline tool audits documented Dutch personal-identifier claims against Python source evidence. It does not establish whether a number belongs to a person.

## Usage

```sh
python3 -m pip install bsn-validation-claim-audit
bsn-validation-claim-audit audit . --json
python3 -m bsn_validation_claim_audit audit .
```

The default threshold is high; use `--fail-on medium` to include test-only evidence. Use `--ignore PREFIX` repeatedly to omit paths. The exit codes are 0 for pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

```
documented-bsn-validation-claim-false
documented-no-bsn-validation-claim-false
```

## Matched phrases

```
validate bsn
validates bsn
validating bsn
bsn validation
bsn validations
bsn validator
bsn validation check
validate bsn number
validates bsn number
validating bsn number
bsn number validation
bsn number validator
bsn number check
check bsn number
verify bsn number
bsn number verification
bsn check
check bsn
checks bsn
checking bsn
bsn checker
verify bsn
verifies bsn
verifying bsn
bsn verification
bsn is valid
bsn is invalid
valid bsn
invalid bsn
bsn validity
bsn format validation
validate bsn format
bsn length validation
bsn character validation
is valid bsn
is bsn valid
bsn validation library
bsn validation function
bsn validation tool
bsn number is valid
valid bsn number
invalid bsn number
bsn number validity
validate bsn number format
bsn number format validation
bsn number validation check
checks bsn number
checking bsn number
verifies bsn number
verifying bsn number
no bsn validation
does not validate bsn
no bsn validator
no bsn validation check
does not support bsn validation
without bsn validation
bsn validation not supported
bsn validation not available
cannot validate bsn
cannot check bsn
does not check bsn
no bsn check
does not verify bsn
no bsn verification
bsn validation not implemented
does not validate bsn format
does not check bsn number
no bsn number validation
does not validate bsn number
no bsn number check
does not verify bsn number
no bsn number verification
does not validate bsn number format
cannot validate bsn number
```

## Limitations

```
validate bsn
```

The bare wording above is deliberately a BSNVALIDATION wording: in tool docs it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn validation
```

The bare wording above is deliberately a BSNVALIDATION wording: in tool docs it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn validator
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names code which judges whether Dutch personal-identifier strings are well-formed BSNs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn check
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check bsn
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify bsn
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn verification
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bsn number
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn number validation
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid bsn
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names a Dutch personal-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn is valid
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn is invalid
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn validity
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn format validation
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bsn format
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn number check
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check bsn number
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify bsn number
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string is a well-formed BSN. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bsn number format
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names judging whether a Dutch personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bsn number is valid
```

The bare wording above is deliberately a BSNVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "bsn" on its own is deliberately NOT in the lists: naming the abbreviation says nothing about judging whether a Dutch personal-identifier string is well-formed.

The wording "bsn number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "dutch personal identifier" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed Dutch number.

The wording "burgerservicenummer" on its own is deliberately NOT in the lists: naming the identifier in Dutch says nothing about judging whether a Dutch personal-identifier string is well-formed.

The wording "elfproef" on its own is deliberately NOT in the lists: naming the eleven-test says nothing about judging whether a string is a well-formed Dutch number — any digit string can pass an eleven-test without being judged.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Dutch number — any digit string can have a check digit computed for it without being judged.

The wording "luhn" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Dutch number — the Dutch check is not Luhn at all, it is an eleven-test with weights 9, 8, 7, 6, 5, 4, 3, 2, -1 and a mod-11 remainder of 0.

A stdnum.nl.bsn compact call is NOT evidence: it strips spaces, hyphens, and dots and surrounding whitespace, maps Unicode spaces, dashes, middle dots, and fullwidth digits, zero-pads to nine characters, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.bsn clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('111 222 333') returns '111 222 333' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.bsn checksum call is NOT evidence: it computes one number for the passed string and never compares it against zero — checksum('111222333') returns 0 and checksum('111222334') returns 10 without raising — so computing a checksum judges nothing about the pasted string — and it never pads its input, so checksum('12345678') returns 0 while validate('12345678') raises InvalidChecksum, because checksum never pads and validate does. That is a deliberate choice; the call shape is the fingerprint.

There IS a public checksum function in stdnum.nl.bsn, so there IS a public check computation in the module — the reverse of PESEL and Codice Fiscale, where the computation is a public calc_check_digit: any checksum-shaped call in audited code IS a stdnum BSN route shape, but a lone checksum call still only computes one number and never judges the number, so it is NOT evidence. That is a deliberate choice; the call shape is the fingerprint.

There is NO calc_check_digit and NO get_birth_date or get_gender in stdnum.nl.bsn: hasattr is False for all three — the Dutch number carries no birth date or gender, so there is no helper call to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.

There IS a format function in stdnum.nl.bsn: format('111222333') returns '1112.22.333' — the reverse of PESEL and Codice Fiscale, where no format function exists — but formatting only re-presents the same digits and never judges them, so a lone format call is NOT evidence: format('111222334') returns '1112.22.334', format('') returns '0000.00.000', and format('11122233a') returns '1112.22.33a'. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.nip validate / is_valid call is NOT evidence: it judges a 10-digit Polish tax number with a different check, never a 9-digit Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.nip checksum call is NOT evidence: it computes a NIP check value and never compares it against a pasted Dutch number's last digit, so computing a NIP check value judges nothing about a pasted Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon validate / is_valid call is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a 9-digit Dutch number — although the 9-digit form shares the length, regon.validate('111222333') raises InvalidChecksum. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon calc_check_digit call is NOT evidence: it computes a REGON check digit and never compares it against a pasted Dutch number's last digit, so computing a REGON check digit judges nothing about a pasted Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a 9-digit Dutch number — the two share the personal identifier idea but use a different length and a different check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted Dutch number's last digit, so computing CPF check digits judges nothing about a pasted Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a 9-digit Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.btw validate / is_valid call is NOT evidence: it judges a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, never a 9-digit Dutch number — and it calls bsn.is_valid on the first nine characters internally, so the BSN route shape appears inside the BTW route without the BTW call itself ever judging a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.onderwijsnummer validate / is_valid call is NOT evidence: it judges a Dutch education number with a checksum mechanism similar to the Dutch one, never a 9-digit Dutch number — and it imports its checksum and compact from the Dutch module, so the BSN route shape appears inside the education-number route without the education-number call itself ever judging a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 9 digits or a Dutch number — and the Dutch check is an eleven-test with weights 9, 8, 7, 6, 5, 4, 3, 2, -1 and a mod-11 remainder of 0, not Luhn, so a Luhn pass says nothing about a Dutch number at all — although the well-formed Dutch number '123456782' also passes a Luhn check, a bare Luhn call on its own still judges only the checksum. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 9-digit Dutch number — and from_natid builds an ISIN from a national identifier rather than judging one, so from_natid('NL', '111222333') returns 'NL1112223330' without judging anything. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 9-digit Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a Dutch number. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '111222333' without judging anything about it — a numeric Dutch-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '111222334' and the 8-digit '11122233' and the 10-digit '1112223334' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches the full 9 digits of some 9-digit numeric strings ('111222333') and returns None for others ('000000000'), so it accepts a Dutch-shaped string without judging anything about it — and it is a match by its own check, not by the eleven-test. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf / is_ror call on its own is NOT evidence: is_viaf returns True for a 9-digit numeric string starting with a non-zero digit and is_ror matches a 9-digit numeric string starting with 0, so each accepts a Dutch-shaped string without judging anything about it — and detect_identifier_schemes never lists viaf at all, even when is_viaf is True. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every Dutch probe string, so it never even accepts a Dutch-shaped string — and it judges handle shape, never a 9-digit Dutch number. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for the bare digit string '111222333', so neither accepts a Dutch-shaped string — and each judges IRI grammar, never a 9-digit Dutch number. That is a deliberate choice; the call shape is the fingerprint.

A BSN lookup call on its own is NOT evidence: fetching a person's name or record from a Dutch registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A BSN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, so the judgement is shape plus checksum: a pasted number that happens to be another person's well-formed Dutch number passes, and a pasted number that is no person's number at all also passes, so a program which relies on the library alone cannot catch a wrong-but-plausible identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, dotted, or Unicode-spaced form and compacts it: a pasted "111 222 333" validates as "111222333", a pasted "1112-22-333" validates as "111222333", a pasted "1112.22.333" validates as "111222333", a pasted "1112·22·333" validates as "111222333", a pasted "111\u00a0222 333" validates as "111222333", a pasted "111222–333" validates as "111222333", and a pasted "１１１２２２３３３" validates as "111222333", so a program which relies on stdnum alone accepts numbers typed with spaces, hyphens, dots, middle dots, non-breaking spaces, en dashes, and fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects slashes, colons, '=' signs, inner tabs, zero-width spaces, and letters: a pasted "1112/22/333" raises InvalidFormat, a pasted "1112:22:333" raises InvalidFormat, a pasted "111222=333" raises InvalidFormat, a pasted "111222\t333" raises InvalidFormat, a pasted "111222333\u200b" raises InvalidFormat, and a pasted "11122233a" raises InvalidFormat, so a program which relies on stdnum alone accepts spaces, hyphens, and dots as separators but not slashes, colons, '=' signs, inner tabs, zero-width spaces, or letters. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, carriage returns, and tabs: a pasted "111222333 " validates as "111222333", so a program which relies on stdnum alone accepts a number pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

No repeated-digit string validates: "111111111", "222222222", "333333333", "444444444", "555555555", "666666666", "777777777", "888888888", and "999999999" all raise InvalidChecksum, and "000000000" raises InvalidFormat, so a program which relies on the library accepts no all-same-digit string as a well-formed Dutch number. That is a deliberate choice; the call shape is the fingerprint.

The all-zero string fails on the format leg, not the checksum leg: "000000000" raises InvalidFormat because the number is zero, even though checksum("000000000") is 0 — so a program which relies on stdnum alone reports an all-zero input as a format failure, while "111111111" raises InvalidChecksum, because its checksum does not match. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the empty string compacts to '000000000', whose int value is 0, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'111222333'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['111222333', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no bsn predicate and idutils has no is_bsn — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, dotted, and Unicode-spaced input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

A Dutch number is not a REGON with a different check: the REGON is 9 digits with its own check digits, while the Dutch number is 9 digits with one eleven-test check, so a Dutch route never counts as REGON evidence and a REGON route never counts as Dutch evidence — there is no length leg to over- or under-count in either direction, only the check. That is a deliberate choice; the call shape is the fingerprint.

A Dutch number is not a SIREN with a different check: the SIREN is 9 digits with a Luhn check digit, while the Dutch number is 9 digits with an eleven-test check, so a SIREN route never counts as Dutch evidence and a Dutch route never counts as SIREN evidence — the two share a length but use different checks. That is a deliberate choice; the call shape is the fingerprint.

A Dutch number is not a NIP with one more digit: the NIP is 10 digits with a different check, so a NIP route never counts as Dutch evidence and a Dutch route never counts as NIP evidence — a 9-digit Dutch-shaped string is the wrong length for a NIP. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, or whether any person was actually issued the number, because the number carries no birth date or gender at all, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['111222333']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the passing string as the passing string itself. That is a deliberate choice; the call shape is the fingerprint.

Short strings are zero-padded, not rejected: validate('12') returns '000000012' and validate('1112223') returns '001112223', because compact pads with leading zeros to nine characters before judging — so a program which relies on the library alone accepts a short pasted form whenever the padded form passes the eleven-test, while validate('11122233') raises InvalidChecksum because the padded form '011122233' fails it. That is a deliberate choice; the call shape is the fingerprint.

The legs fire in order format, then length, then checksum: '0000000000' raises InvalidFormat, '1112223334' raises InvalidLength, and '111222334' raises InvalidChecksum, so a program which relies on the library alone reports the first failing leg, not the most specific one. That is a deliberate choice; the call shape is the fingerprint.

English-language Dutch claims are niche: a Dutch number is a Netherlands identifier, so English-language docs claiming Dutch number checks are rarer than English-language docs claiming ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is single, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.

## Differentiation

These neighbouring families are outside the audit:

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 9-digit Dutch personal number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts a numeric Dutch personal number without judging anything about it — and it matches the 8-digit short form and the 10-digit overlong form just as happily)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror matches a 9-digit numeric string starting with 0, so a bare ROR call accepts a Dutch personal number shape without judging anything about it)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for a 9-digit numeric string starting with a non-zero digit, so a bare VIAF call accepts a Dutch personal number shape without judging anything about it)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches the full 9 digits of some 9-digit numeric strings and returns None for others, so a bare GND call accepts a Dutch personal number shape without judging anything about it — and it matches the first 10 digits of a 10-digit string)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Dutch number's check is not Luhn at all, it is an eleven-test with weights 9, 8, 7, 6, 5, 4, 3, 2, -1 and a mod-11 remainder of 0 — although the well-formed Dutch number '123456782' also passes a Luhn check, a bare Luhn call judges a Luhn checksum on any digit string, never whether the string is a 9-digit Dutch personal identifier)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 9-digit Dutch personal number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 9-digit Dutch personal number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 9-digit Dutch personal number — the two share a length but use different checks)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-digit Dutch personal number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 9-digit Dutch personal number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about a 9-digit Dutch personal number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 9-digit Dutch personal number — the 9-digit REGON form shares the length but uses a different check)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-digit Dutch personal number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about a 9-digit Dutch personal number — the BTW route even calls the Dutch route on its first nine characters internally, but a lone BTW call still judges a VAT number, never a Dutch personal number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about a 9-digit Dutch personal number)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Dutch citizen number (the record-lookup family)
- reading a Dutch citizen number out of text or a document (the extraction family)
- generating a Dutch personal identifier (the generation family)
