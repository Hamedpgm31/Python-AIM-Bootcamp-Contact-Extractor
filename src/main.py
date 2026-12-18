"""Entry point of Contact Extractor."""


def main():
    try:
        from app import run
        run()
    except ImportError:
        print("Missing library. Run: pip install -r requirements.txt")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
