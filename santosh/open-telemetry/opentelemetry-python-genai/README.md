# open-telemetry/opentelemetry-python-genai

Organization: OpenTelemetry · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [open-telemetry/opentelemetry-python-genai](https://github.com/open-telemetry/opentelemetry-python-genai)

## [#1382](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1382): fix(agno): set server.address on embeddings spans

- **Status:** Waiting for review (opened 2026-12-24)
- **Problem:** agno embeddings spans have no server address
- **Change:** The address and port are read from the client or its base URL.
- **Issue:** [open-telemetry/opentelemetry-python-genai#1371](https://github.com/open-telemetry/opentelemetry-python-genai/issues/1371)
- **Tests:** agno tests, type check and conformance tests pass.
- **Next step:** Answer the 2 open review comments. The code changes are already pushed
- **Branch and size:** into `main`, +361 -12 lines
- **Code:** [pr-1382.diff](pr-1382.diff)

## [#1383](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1383): fix: set openai.api.type on Chat Completions spans

- **Status:** Waiting for review (opened 2026-12-24)
- **Problem:** Chat Completions spans have no `openai.api.type`
- **Change:** The attribute is set in four instrumentations.
- **Issue:** [open-telemetry/opentelemetry-python-genai#1366](https://github.com/open-telemetry/opentelemetry-python-genai/issues/1366)
- **Tests:** Tests for the four packages, type check and conformance tests were run. Some unrelated tests fail on Windows.
- **Next step:** Answer the 4 open review comments, and open an issue for re-recording the generated test recordings
- **Branch and size:** into `main`, +745 -6 lines
- **Code:** [pr-1383.diff](pr-1383.diff)

## [#1384](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1384): fix(langchain): set server.address on chat and completion spans

- **Status:** Waiting for review (opened 2026-12-24)
- **Problem:** LangChain spans have no server address
- **Change:** The address and port are set for OpenAI and Anthropic models.
- **Issue:** [open-telemetry/opentelemetry-python-genai#1372](https://github.com/open-telemetry/opentelemetry-python-genai/issues/1372)
- **Tests:** langchain tests, type check and conformance tests were run. Some unrelated tests fail on Windows.
- **Next step:** Answer the 2 open review comments, and open an issue for re-recording the generated test recording
- **Branch and size:** into `main`, +366 -90 lines
- **Code:** [pr-1384.diff](pr-1384.diff)
