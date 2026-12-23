# Kit for carrying out the cross-field comparison

Documents and tools with which a third party can carry out the comparison defined in Section 8 and Appendices A–C of *Three Terms as a Common Descriptive Scheme Across Fields: Comparison with Existing Frameworks, Distinctive Features and Limitations, and a Design for Testing*, version 1. The procedures and sheets have never been used with human participants, and the output of the tools does not test any prediction. The author has no plan to carry out the study.

| File | Contents |
|---|---|
| [KIT.md](KIT.md) | Stages and roles, script for the administrator, sheets, brief for authors of materials, coding manual, form of the data, list of values to be fixed before registration (20 items), points added to the paper by the kit (7 items), points left open by the paper (8 items). AI-produced translation |
| [KIT.ja.md](KIT.ja.md) | The Japanese version (authoritative) |
| `tools/kit.py` | Assignment, screening against the word list, masking, κ, validation of tables, fingerprints. Python standard library only |
| `tools/test_kit.py` | Tests of the tools (10) |
| `tools/wordlist.json` | Initial proposal for the word list (Japanese, English) |
| `templates/` | Templates of the four tables |
| `practice/` | One practice case (Japanese, English), its answer key, an example joint sheet, and example judgements by two coders (`P1.example.coding.csv`) |

**Cases for the confirmatory analysis are not included.** Section 8.2 of the paper requires cases written by people not involved in devising the three terms or carrying out the study, who are not shown the terms. The case in `practice/` was written by people who know the terms (the author and a conversational AI) and is to be used only for training administrators and coders and for checking the legibility of the sheets. It must not be used in the main study or in the preliminary trial.

Documents are provided under CC BY 4.0 and programs under the MIT License. Corrections, proposals of better procedures, and results of trials are welcome through Issues.
