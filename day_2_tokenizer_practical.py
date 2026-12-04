
import tiktoken

# Select a tokenizer encoding
encoding = tiktoken.get_encoding("o200k_base")

# Different types of input
samples = {
    "English Paragraph": """
    Artificial intelligence can help businesses
    automate repetitive tasks and improve productivity.
    """,

    "Hindi Text": """
    कृत्रिम बुद्धिमत्ता व्यवसायों को दोहराए जाने वाले
    कार्यों को स्वचालित करने और उत्पादकता बढ़ाने में मदद कर सकती है।
    """,

    "Java Code": """
    public class Invoice {
        private double amount;

        public double getAmount() {
            return amount;
        }
    }
    """,

    "Numbers": """
    12345, 67890, 112233, 445566, 778899
    """
}

# Count tokens for every sample
for name, text in samples.items():

    tokens = encoding.encode(text)

    print(f"\n--- {name} ---")
    print("Token Count:", len(tokens))
    print("Token IDs:", tokens)

    # Decode tokens to verify
    decoded_text = encoding.decode(tokens)
    print("Decoded Text:", decoded_text)
