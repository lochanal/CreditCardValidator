# app.py
import streamlit as st
import re

def luhn_check(number: str) -> bool:
    """Return True if number passes Luhn algorithm, otherwise False."""
    digits = [int(d) for d in number[::-1]]
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d = d * 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0

def guess_card_type(number: str) -> str:
    """Return a simple guess of card type based on common BIN patterns."""
    if re.match(r"^4", number):
        return "Visa"
    if re.match(r"^(5[1-5]|2[2-7])", number):
        return "MasterCard"
    if re.match(r"^3[47]", number):
        return "American Express"
    if re.match(r"^(6011|65|64[4-9]|622)", number):
        return "Discover / Diner's / JCB (possible)"
    return "Unknown"

def format_card(number: str) -> str:
    """Return nicely spaced card number (groups of 4)."""
    return " ".join(number[i:i+4] for i in range(0, len(number), 4))

st.set_page_config(page_title="Luhn Credit Card Validator", page_icon="💳")

st.title("Luhn Credit Card Validator")

st.write("Enter a credit/debit card number and this app will check it using the Luhn algorithm.")

card_input = st.text_input("Card number", placeholder="e.g. 4111 1111 1111 1111")

if card_input:
    # Clean input to digits only
    digits_only = re.sub(r"\D", "", card_input)
    if not digits_only:
        st.error("Please enter at least one digit.")
    else:
        # Basic length check (most cards are 13-19 digits)
        if len(digits_only) < 12 or len(digits_only) > 19:
            st.warning("Number length looks unusual. Most card numbers are 13 to 19 digits.")
        is_valid = luhn_check(digits_only)
        card_type = guess_card_type(digits_only)

        st.markdown(f"**Card (clean):** `{digits_only}`")
        st.markdown(f"**Formatted:** {format_card(digits_only)}")
        st.markdown(f"**Guessed type:** {card_type}")
        if is_valid:
            st.success("Credit Card Number Is Valid ✅")
        else:
            st.error("Credit Card Number Is Invalid ❌")

st.markdown("---")
st.write("Test numbers you can try (these are dummy/test numbers):")
st.code("""Visa: 4111 1111 1111 1111
MasterCard: 5555 5555 5555 4444
Amex: 3782 822463 10005
Discover: 6011 1111 1111 1117""")
