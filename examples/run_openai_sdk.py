from openai import OpenAI

from sdk_common import build_prompt, require_environment_variable, save_response


def run() -> None:
    api_key = require_environment_variable("OPENAI_API_KEY")
    model = require_environment_variable("OPENAI_MODEL")
    prompt = build_prompt()

    with OpenAI(api_key=api_key) as client:
        result = client.responses.create(model=model, input=prompt)

    save_response(
        sdk="openai",
        package="openai",
        model=model,
        prompt=prompt,
        response=result.output_text,
    )


if __name__ == "__main__":
    run()
