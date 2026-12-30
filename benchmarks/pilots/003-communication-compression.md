# Compact communication examples — descriptive compression check

Date: 2026-12-30. Three deliberately verbose fictional messages were rewritten using [Controlled Clarity](../../principles/communication.md). Counted characters (JavaScript string length; includes spaces, one code unit for the arrow in this sample) and whitespace-separated words. This is a demonstration of compression, not a controlled token, comprehension, time or model performance experiment. The original examples were author-created, not representative samples of actual agents. The recipient must still understand and correctly act on the message.

| Example | Original characters | Compact characters | Original words | Compact words |
|---|---:|---:|---:|---:|
| QA request | 369 | 123 | 71 | 23 |
| Human status | 417 | 112 | 75 | 16 |
| Critical readback | 344 | 130 | 53 | 22 |
| Total | 1130 | 365 | 199 | 61 |

Character reduction 67.7%; whitespace word reduction 69.3%. Actual tokenizer counts unavailable. Critical confirmation still requires the subsequent readback and confirmation; the sample measures only the initial instruction, not the entire closed loop.

## QA request

Original: Hello, I hope you are doing well. I wanted to let you know that our quality assurance testing has revealed a problem with the reward claim functionality. When the client sends the same claim ID twice, the server grants twenty coins instead of ten. Could you please take a look at this and let me know whether you can fix it? The relevant build is 17 and the test is R2.

Compact: REQ R2 → Dev: Build 17. Claim X twice grants 20 coins; expected 10. Diagnose and propose fix. Reply with result or blocker.

## Human status

Original: I just wanted to give you an update on how the testing has been going. We have managed to finish the six serialized reward claim tests successfully, which is good news. However, we have not yet had the opportunity to verify the behavior when two requests happen at exactly the same time, so that is still something that would need to be taken into consideration before we could say the change is ready for production.

Compact: All 6 serialized reward tests pass. Concurrent requests remain untested. Do not deploy until concurrency passes.

## Critical readback

Original: Before proceeding with the proposed operation, I would like to make sure that you have understood the request exactly as intended. You should run the migration against staging, not production, using revision abc123. Please do not make any changes to production. Confirm that you understand the environment and revision before taking any action.

Compact: REQ M7 → Ops: Run migration on staging only, revision abc123. No production writes. Read back target + revision; wait for CONFIRM.

Next: run matched randomized tasks using the actual model tokenizer and host measurements. Track all prompt, context, output, tool-call and retry tokens where available, plus completion, comprehension, corrective follow-ups, latency and omissions. Do not shorten by removing safety-critical constraints or necessary evidence. Compare full conversations, not just individual packets.
