import unittest

from check_rules import check, check_roles, required_roles

GOOD = "# Rules\n\nIntro.\n\n## Every repo\n\n- Commit `renovate.json`.\n"


class CheckRulesTest(unittest.TestCase):
    def test_a_well_formed_file_passes(self):
        self.assertEqual(check("web.md", GOOD), ([], []))

    def test_a_stack_file_may_start_at_a_section(self):
        self.assertEqual(check("web.md", "## Web\n\n- Use `pnpm`.\n"), ([], []))

    def test_a_file_must_start_with_a_heading(self):
        errors, _ = check("web.md", "Intro.\n\n## Web\n\n- Use `pnpm`.\n")
        self.assertIn("must start with", errors[0])

    def test_prose_under_a_section_fails(self):
        errors, _ = check("web.md", GOOD + "Some prose.\n")
        self.assertIn("bullets", errors[0])

    def test_an_empty_section_fails(self):
        errors, _ = check("web.md", GOOD + "\n## Empty\n")
        self.assertIn("no rules", errors[0])

    def test_a_vague_word_fails(self):
        errors, _ = check("web.md", GOOD + "- You should add a linter, e.g. oxlint.\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("'should'", errors[0])

    def test_a_retry_is_not_a_try(self):
        self.assertEqual(check("web.md", GOOD + "- Retry `GET` only.\n")[0], [])

    def test_going_over_the_word_budget_fails(self):
        errors, _ = check("web.md", GOOD + "- `x` " + "word " * 300 + "\n")
        self.assertIn("over the budget of 300", errors[0])

    def test_core_has_a_bigger_budget(self):
        self.assertEqual(check("core.md", GOOD + "- `x` " + "word " * 300 + "\n")[0], [])

    def test_a_rule_with_no_artefact_only_warns(self):
        errors, warnings = check("web.md", GOOD + "- Keep it simple.\n")
        self.assertEqual(errors, [])
        self.assertIn("names no file", warnings[0])


    def test_core_lists_the_roles_under_its_heading(self):
        core = "## Roles every stack file fills\n\n- **lint**: a linter.\n- **format**: a formatter.\n\n## Next\n\n- **other**: x.\n"
        self.assertEqual(required_roles(core), ["lint", "format"])

    def test_a_stack_file_that_fills_every_role_passes(self):
        self.assertEqual(check_roles("web.md", "- **lint**: oxlint.\n- **format**: Prettier.\n", ["lint", "format"]), [])

    def test_a_missing_role_fails(self):
        errors = check_roles("web.md", "- **lint**: oxlint.\n", ["lint", "format"])
        self.assertEqual(errors, ["web.md: no '- **format**:' line for the format role"])

    def test_a_repeated_or_unknown_role_fails(self):
        errors = check_roles("web.md", "- **lint**: a.\n- **lint**: b.\n- **docs**: c.\n", ["lint"])
        self.assertEqual(len(errors), 2)


if __name__ == "__main__":
    unittest.main()
