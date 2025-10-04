import subprocess
import pytest


def run_program(input_string):
    """Run the compiled program with the given input and return its output."""
    result = subprocess.run(
        ["./main"],
        input=input_string,
        capture_output=True,
        text=True
    )
    return result.stdout + result.stderr, result.returncode


class TestFraction:
    """Test suite for the Fraction class."""

    def test_default_constructor(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the default constructor" in output

    def test_custom_constructor(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the custom constructor" in output

    def test_custom_constructor_multiple_calls(self):
        output, _ = run_program("3 4 5 6 7 8")
        count = output.count("I am in the custom constructor")
        assert count >= 3, f"Expected ≥3 custom constructor calls, got {count}"

    def test_copy_constructor(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the copy constructor" in output

    def test_move_constructor(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the move constructor" in output

    def test_assignment_operator_lvalue(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the assignment operator (lvalue)" in output

    def test_assignment_operator_rvalue(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the assignment operator (rvalue)" in output

    def test_plus_operator(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the plus operator" in output

    def test_multiplication_operator(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the multiplication operator" in output

    def test_stream_operator(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the << operator" in output

    def test_stream_operator_multiple_calls(self):
        output, _ = run_program("3 4 5 6 7 8")
        count = output.count("I am in the << operator")
        assert count >= 4, f"Expected ≥4 << operator calls, got {count}"

    def test_convert_to_decimal(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the convertToDecimal" in output

    def test_destructor(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "I am in the destructor" in output

    def test_fraction_output(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "3/4" in output

    def test_decimal_output(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "0.75" in output

    def test_addition_result(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "/" in output

    def test_addition_computation(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "24/16" in output

    def test_multiplication_result(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "/" in output

    def test_multiplication_computation(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "15/24" in output

    def test_inheritance(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "f2 as decimal" in output

    def test_multiple_destructors(self):
        output, _ = run_program("3 4 5 6 7 8")
        count = output.count("I am in the destructor")
        assert count >= 6, f"Expected ≥6 destructors, got {count}"

    def test_all_features_present(self):
        output, _ = run_program("3 4 5 6 7 8")
        required = [
            "default constructor", "custom constructor", "copy constructor",
            "move constructor", "assignment operator (lvalue)",
            "assignment operator (rvalue)", "plus operator",
            "multiplication operator", "<< operator",
            "convertToDecimal", "destructor"
        ]
        for f in required:
            assert f in output, f"Missing: {f}"

    def test_memory_management(self):
        output, code = run_program("3 4 5 6 7 8")
        assert code == 0

    def test_divide_by_zero_first_fraction(self):
        output, code = run_program("3 0 5 6 7 8")
        assert "I am in the custom constructor" in output
        assert "Caught a runtime error!" in output
        assert code == 0

    def test_divide_by_zero_second_fraction(self):
        output, code = run_program("3 4 5 0 7 8")
        assert "I am in the custom constructor" in output
        assert "Caught a runtime error!" in output
        assert code == 0

    def test_divide_by_zero_third_fraction(self):
        output, code = run_program("3 4 5 6 7 0")
        assert "I am in the custom constructor" in output
        assert "Caught a runtime error!" in output
        assert code == 0

    def test_valid_fractions_no_exception(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "Caught a runtime error!" not in output

    def test_different_fractions(self):
        output, code = run_program("1 2 3 5 7 9")
        assert code == 0
        assert "1/2" in output
        assert "0.5" in output

    def test_negative_numerators(self):
        output, code = run_program("-3 4 5 6 7 8")
        assert code == 0
        assert "-3/4" in output

    def test_large_denominators(self):
        output, code = run_program("1 100 2 200 3 300")
        assert code == 0
        assert "1/100" in output

    def test_assignment_operators_both_called(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "assignment operator (lvalue)" in output
        assert "assignment operator (rvalue)" in output

    def test_f2_f3_same_value(self):
        output, _ = run_program("3 4 5 6 7 8")
        assert "f2 =" in output
        assert "f3 =" in output
        assert "3/4" in output


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
