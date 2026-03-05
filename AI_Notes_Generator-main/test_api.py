"""
Simple test script to test the API endpoint
Run this after starting the Flask server
"""

import requests
import json

# Test text
test_text = """
Artificial Intelligence (AI) is transforming the way we work and live. 
Machine learning algorithms can analyze vast amounts of data to identify patterns 
that humans might miss. Natural language processing enables computers to understand 
and generate human language. Computer vision allows machines to interpret visual 
information. These technologies are being applied across various industries including 
healthcare, finance, education, and transportation. AI has the potential to solve 
complex problems and improve efficiency, but it also raises important ethical questions 
about privacy, bias, and job displacement.
"""

def test_api():
    url = "http://127.0.0.1:5000/api/generate"
    
    payload = {
        "text": test_text
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print("Testing API endpoint...")
        print(f"Sending request to: {url}")
        print(f"Text length: {len(test_text)} characters\n")
        
        response = requests.post(url, json=payload, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n✅ Success!")
            print(f"\nGenerated Notes:\n{data['notes']}")
            print(f"\nOriginal Length: {data['original_length']} characters")
            print(f"Notes Length: {data['notes_length']} characters")
        else:
            print(f"\n❌ Error: {response.text}")
    
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to server.")
        print("Make sure Flask is running: python app.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_api()
