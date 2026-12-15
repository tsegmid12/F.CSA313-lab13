import asyncio

from sdk_common import build_prompt, require_environment_variable, save_response


async def run() -> None:
    from copilot import CopilotClient
    from copilot.session_events import AssistantMessageData

    token = require_environment_variable("COPILOT_GITHUB_TOKEN")
    model = require_environment_variable("COPILOT_MODEL")
    prompt = build_prompt()

    async with CopilotClient(
        mode="empty",
        github={"token": token},
    ) as client:
        async with await client.create_session(model=model) as session:
            event = await session.send_and_wait(prompt)

    if event is None or not isinstance(event.data, AssistantMessageData):
        raise RuntimeError("Copilot SDK completed without an assistant text response.")

    save_response(
        sdk="github-copilot",
        package="microsoft-copilot-sdk",
        model=model,
        prompt=prompt,
        response=event.data.content,
    )


if __name__ == "__main__":
    asyncio.run(run())
