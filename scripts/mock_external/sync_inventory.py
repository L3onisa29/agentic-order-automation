import json


def main() -> None:
    print(
        json.dumps(
            {
                "source": "mock-external-system",
                "status": "ready",
                "records": [],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
