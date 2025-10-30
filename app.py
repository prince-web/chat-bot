import google.generativeai as genai
import os
import pkg_resources # Import pkg_resources to check version

# --- DEBUGGING LINES ---
try:
    # Get the installed version of the library
    version = pkg_resources.get_distribution("google-generativeai").version
    print(f"DEBUG: google-generativeai version found: {version}")
except pkg_resources.DistributionNotFound:
    print("DEBUG: google-generativeai library not found!")
    exit(1)

# Check if the version is recent enough (needs at least 0.5.0 for v1 API)
try:
    major, minor, _ = map(int, version.split('.'))
    if major == 0 and minor < 5:
         print(f"DEBUG: WARNING! Version {version} is too old. Expecting 0.5.0 or higher.")
except ValueError:
    print(f"DEBUG: Could not parse version {version}")
# --- END DEBUGGING LINES ---


# Get the API key from the environment variable
api_key = os.environ.get('GOOGLE_API_KEY')

if not api_key:
    print("Error: GOOGLE_API_KEY environment variable not set.")
    exit(1)

# Configure the generative AI client
genai.configure(api_key=api_key)

# --- Use the available model identifier ---
# Changed 'gemini-pro' to 'gemini-pro-latest' based on list_models output
model = genai.GenerativeModel('gemini-pro-latest')
# --- End model initialization ---


chat = model.start_chat(history=[])

print("Chatbot is ready! Type 'quit' to exit.")
print("=======================================")

while True:
    # Get input from the user
    user_input = input("You: ")

    if user_input.lower() == 'quit':
        print("Bot: Goodbye!")
        break

    try:
        # Send the message to the model
        response = chat.send_message(user_input)
        print(f"Bot: {response.text}")
    except Exception as e:
        # Print the full error details for debugging
        import traceback
        print(f"An error occurred: {e}")
        # traceback.print_exc() # Uncomment for more detailed traceback if needed