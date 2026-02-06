#go here  https://chatgpt.com/c/69850986-1c20-8325-95b0-dc433c2e33e3 and implement the streamlit application logic:

import streamlit as st
import matplotlib.pyplot as plt

# ---------------------------
# Helper functions
# ---------------------------

def reverse_number(n: int) -> int:
    return int(str(n)[::-1])

def is_palindrome(n: int) -> bool:
    s = str(n)
    return s == s[::-1]

def reverse_and_add_sequence(n: int, max_iter: int):
    sequence = [n]
    details = []

    current = n
    for i in range(1, max_iter + 1):
        rev = reverse_number(current)
        new_val = current + rev

        if i <= 5:
            details.append(
                f"Step {i}: {current} + {rev} = {new_val}"
            )

        sequence.append(new_val)

        if is_palindrome(new_val):
            return sequence, details, i, True

        current = new_val

    return sequence, details, max_iter, False

# ---------------------------
# Streamlit UI
# ---------------------------

st.title("🔁 Reverse-and-Add Palindrome Checker")
st.subheader("Developed by: Al Yazdani",divider=True)
st.write(
    """
    This app explores the **reverse-and-add** process.
    Enter a number, repeatedly reverse its digits and add,
    and see whether a palindrome appears.
    """
)

candidate = st.text_input(
    "Candidate number",
    value="89"
)

max_iter = st.number_input(
    "Maximum iterations",
    min_value=1,
    max_value=10000,
    value=100,
    step=1
)

run_button = st.button("Run checker")

# ---------------------------
# Run logic
# ---------------------------

if run_button:
    if not candidate.isdigit():
        st.error("Please enter a valid non-negative integer.")
    else:
        n = int(candidate)

        with st.spinner("Running reverse-and-add process..."):
            seq, details, steps, found = reverse_and_add_sequence(n, max_iter)

        st.subheader("Result")

        if found:
            st.success(f"Palindrome found after {steps} steps: {seq[-1]}")
        else:
            st.warning(
                f"No palindrome found within {max_iter} iterations."
            )

        # ---------------------------
        # Details (first five steps)
        # ---------------------------

        st.subheader("First five reverse-and-add steps")
        if details:
            for d in details:
                st.text(d)
        else:
            st.text("No steps recorded.")

        # ---------------------------
        # Full sequence
        # ---------------------------

        st.subheader("All numbers generated")
        st.write(seq)

        # ---------------------------
        # Plot
        # ---------------------------

        st.subheader("Growth of numbers over iterations")

        fig, ax = plt.subplots()
        ax.plot(range(len(seq)), seq, "o", markersize=4)
        ax.set_yscale("log")   # 👈 log scale here
        ax.set_xlabel("Iteration")
        ax.set_ylabel("Value (log scale)")
        ax.set_title("Reverse-and-Add Sequence (Log Scale)")
        st.pyplot(fig)



