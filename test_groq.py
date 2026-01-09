#!/usr/bin/env python3
"""
GROQ API TEST SCRIPT
Simple test to verify Groq API is working correctly
"""

import os
import sys

def load_api_key():
    """Get Groq API key from environment or .env file"""
    # Try environment variable first
    api_key = os.getenv("GROQ_API_KEY")
    if api_key and api_key != "your_groq_api_key_here":
        return api_key

    # Try .env file
    try:
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    key = line.split("=", 1)[1].strip().strip('"\'')
                    if key and key != "your_groq_api_key_here":
                        return key
    except FileNotFoundError:
        pass

    return None

def test_groq_import():
    """Test if Groq package is available"""
    try:
        from groq import Groq
        print("✅ Groq package imported successfully")
        return True
    except ImportError:
        print("❌ Groq package not found - run: pip install groq")
        return False

def test_groq_models(api_key):
    """Test different Groq models"""
    if not api_key:
        return False

    try:
        from groq import Groq
        client = Groq(api_key=api_key)

        # Models to test (in priority order)
        models_to_test = [
            "llama-3.1-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
            "llama2-70b-4096"
        ]

        working_models = []
        failed_models = []

        print("\n🧪 Testing Groq models...")

        for model in models_to_test:
            try:
                print(f"   Testing {model}...")
                completion = client.chat.completions.create(
                    messages=[
                        {"role": "user", "content": f"Say 'Model {model} is working!'"}
                    ],
                    model=model,
                    temperature=0.0,
                    max_tokens=50,
                    timeout=10
                )

                response = completion.choices[0].message.content.strip()
                print(f"   ✅ {model}: {response}")
                working_models.append(model)

            except Exception as e:
                error_msg = str(e)[:100]
                print(f"   ❌ {model}: {error_msg}...")
                failed_models.append((model, error_msg))

        return working_models, failed_models

    except Exception as e:
        print(f"❌ Groq client error: {e}")
        return [], []

def test_rag_workflow(api_key):
    """Test a simple RAG workflow with Groq"""
    if not api_key:
        return

    try:
        from groq import Groq
        client = Groq(api_key=api_key)

        print("\n🧠 Testing RAG workflow with Groq...")

        # Simple RAG test
        context = """
        The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars in Paris, France.
        It is named after engineer Gustave Eiffel, whose company designed and built the tower.
        The tower is 324 metres tall, about the same height as an 81-storey building.
        It was completed in 1889 and has become a global cultural icon of France.
        """

        question = "How tall is the Eiffel Tower?"

        rag_prompt = f"""Answer this question based ONLY on the provided context:

CONTEXT:
{context}

QUESTION: {question}

ANSWER:"""

        completion = client.chat.completions.create(
            messages=[{"role": "user", "content": rag_prompt}],
            model="llama-3.1-8b-instant",  # Use fastest model for test
            temperature=0.0,
            max_tokens=200
        )

        answer = completion.choices[0].message.content.strip()
        print(f"✅ RAG Answer: {answer}")

        if "324" in answer or "metres" in answer.lower():
            print("🎯 Correct! Groq understood the context perfectly.")
        else:
            print("⚠️  Unexpected answer, but RAG workflow is working.")

    except Exception as e:
        print(f"❌ RAG test failed: {e}")

def main():
    """Main test function"""
    print("⚡ GROQ API TEST")
    print("=" * 40)

    # Test import
    if not test_groq_import():
        print("\n❌ Cannot proceed without Groq package")
        print("Install with: pip install groq")
        return

    # Get API key
    api_key = load_api_key()
    if not api_key:
        print("\n❌ No Groq API key found!")
        print("\n🔑 Get your FREE Groq API key:")
        print("1. Go to: https://console.groq.com/keys")
        print("2. Sign up/log in")
        print("3. Create API key")
        print("4. Add to .env file: GROQ_API_KEY=your_key_here")
        return

    print(f"✅ API Key loaded: {api_key[:10]}...")

    # Test models
    working_models, failed_models = test_groq_models(api_key)

    # Show results
    print("\n" + "=" * 50)
    print("📊 GROQ TEST RESULTS")
    print("=" * 50)

    if working_models:
        print(f"✅ WORKING MODELS ({len(working_models)}):")
        for model in working_models:
            print(f"   • {model}")
        print(f"\n🏆 RECOMMENDED: {working_models[0]}")
    else:
        print("❌ No working models found")

    if failed_models:
        print(f"\n❌ FAILED MODELS ({len(failed_models)}):")
        for model, error in failed_models:
            print(f"   • {model}: {error[:50]}...")

    # Test RAG workflow
    if working_models:
        test_rag_workflow(api_key)

    # Final status
    print("\n🚀 NEXT STEPS:")
    if working_models:
        print("✅ Groq is ready! Run your RAG system:")
        print("   streamlit run bulletproof_app.py")
        print("   or: python run_groq_rag.py")
        print("   or: double-click run_groq.bat")
    else:
        print("❌ Fix API issues first:")
        print("   • Check API key at https://console.groq.com/keys")
        print("   • Verify internet connection")
        print("   • Check account limits")

    print("=" * 50)

if __name__ == "__main__":
    main()
