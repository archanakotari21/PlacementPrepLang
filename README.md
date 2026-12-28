# PlacementPrepLang
AIML, 5th Semester | East West Institute of Technology, Bengaluru

## Run offline
Extract the whole ZIP. Open the PlacementPrepLang folder in VS Code and select Terminal > New Terminal. Use Python 3.10–3.13. On Mac or Linux run:

    python3 app.py

On Windows use py app.py. Keep the terminal open. If your browser does not open automatically, copy the local URL printed there. Stop with Ctrl+C. The editor does not save changes. Edit files in examples to keep your changes. No pip install or Java needed to run. Keep the wheels folder with the program. The included ANTLR Python runtime is version 4.13.2 (see ANTLR-LICENSE.txt).

## Lab demo
1. Start with eligible. Student A satisfies TechCorp's requirements. Expand ANTLR parse tree and locate the check node. Parentheses show which tokens belong to each rule.
2. Set the student CGPA to 7.0, then 6.99. Run after each edit. The minimum includes equality.
3. Select missing skill. The student meets all academic conditions but lacks SQL.
4. Select batch to compare two records. Check each FAIL line.
5. Select lexical error (@), syntax error (missing semicolon) and invalid score (11). Errors use one-based line:column. A malformed program stops before any decisions. Fix the value and run again.

## Terminal and tests
    python3 main.py examples/eligible.ppl --tree
    python3 main.py examples/batch.ppl
    python3 test_project.py -v

Use --tree to print the full tree after successful validation. Compare with outputs/*.txt. Invalid programs exit with status 1. A valid program with an ineligible student exits with status 0.

## Language and implementation
Use examples/eligible.ppl as a template. All declarations precede the checks. Keep the field order and uppercase keywords. Use double quotes for names and skills, brackets for skill lists, and semicolons after fields and requests. Names are case sensitive and unique within their type. Skills ignore case. Empty skill lists are allowed. Use // for line comments.

13 constructs: COMPANY and its five fields MIN_CGPA, MAX_BACKLOGS, MIN_TENTH, MIN_TWELFTH, REQUIRED_SKILLS, plus STUDENT and its five fields CGPA, BACKLOGS, TENTH, TWELFTH, SKILLS, plus CHECK_ELIGIBILITY. FOR connects the two names.

PlacementPrepLang.g4 defines tokens and parser rules. The generated lexer converts text into tokens. The parser checks their order and builds a tree. In main.py, Evaluator visits declarations to store validated records and visits checks to compare them. CGPA must be 0–10, school percentages 0–100, and backlogs a non-negative integer. All minimums and maximums are inclusive. Every required skill must be present. Eligibility applies only to the sample rules, not a hiring decision.

## Optional grammar regeneration
Only after editing the grammar, obtain the ANTLR 4.13.2 complete JAR from https://www.antlr.org/download.html and place it beside the grammar. With Java 11 or later run:

    java -jar antlr-4.13.2-complete.jar -Dlanguage=Python3 -visitor -no-listener PlacementPrepLang.g4

Update the visitor and tests if you change the rule names or meaning. Generated files should not be edited by hand.

## Lexer and parser demonstration on Windows
Run py app.py from the extracted folder. The browser uses stages.py to show the token stream and parser results separately. Choose eligible, open View token table and find MIN_CGPA, 7.0 and the semicolon on line 2. Open Explore parse tree and expand minCgpa. Try lexical error (partial tokens, parser skipped), syntax error (lexer succeeds, parser stops) and invalid score (valid tree, semantic error). The tree remains available for semantic errors. The CLI uses the same grammar and evaluator.
