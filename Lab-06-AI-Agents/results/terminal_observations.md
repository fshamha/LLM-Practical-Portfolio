# Additional test observations

- The first degree duration test returned an unavailable-information answer even though the correct passage was retrieved. After simplifying the prompt, the agent returned four years and cited page 12.
- Without the `Handbook:` prefix, the agent selected memory search instead of document search.
- For the tuition fee question, the terminal returned: “The information about the annual tuition fee for Computer Science could not be found in the provided excerpts.” No screenshot was captured for this test.
- The initial Calculator test opened the application but did not enter the calculation. After testing a different library that was later blocked by Windows Application Control, the final implementation used separate keyboard commands and focus checks. The result was visually verified.
- Initially, the final response sometimes contradicted a successful tool output. Returning the actual tool result directly resolved this issue in the repeated tests.
- The Google Calendar token had expired or been revoked. Signing in again restored schedule retrieval. A test event was then created with confirmation and verified in Calendar.
- An earlier calendar test also confirmed that declining approval cancels event creation. Existing event conflicts are not checked.
