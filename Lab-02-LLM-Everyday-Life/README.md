# Lab 02 — AI in Everyday Challenges

**Module:** PUSL3205 — Large Language Models and Generative AI  
**Group:** 6 — The Plastic Problem  
**Product:** EcoReward

## Objective

Explore how large language models can support product development for an everyday student problem, applying critical thinking, creativity and problem solving. The lab requires a product concept, name, key features, target users and a visual prototype.

## Problem and target users

University students frequently rely on disposable cups, bottles, food containers and bags because they are convenient. Reusable alternatives can require extra effort and offer little immediate incentive. EcoReward targets university students who purchase food and drinks or use refill facilities on campus.

## Product concept and development

EcoReward is a proposed reward system linked to a student ID. Students receive EcoPoints for verified actions that reduce single-use plastic. The presentation establishes the following design:

1. Identify the student plastic-waste problem and the convenience barrier.
2. Develop a student-ID-based reward concept.
3. Define transparent points for verified plastic-reducing actions.
4. Design a visual mock-up showing checkout, points, avoided items and campus credit.
5. Define a separate role for the LLM as an Eco Assistant.

This sequence summarizes the design shown in the presentation, rather than a verified record of the original brainstorming conversation.

## Tasks and implementation

| Required task | Outcome |
|---|---|
| Product name and concept | EcoReward — rewards for verified plastic-saving actions |
| Target user | University students using campus services |
| Key features | ID scanning, action verification, EcoPoints, reward redemption and an Eco Assistant |
| Visual prototype | Slide 5 illustrates checkout and an example rewards dashboard |
| Presentation | Six slides and a script prepared for three presenters |

### Reward rules

| Action | EcoPoints |
|---|---:|
| Use a reusable coffee cup | +5 |
| Refill a reusable water bottle | +3 |
| Choose plastic-free packaging | +4 |
| Return a reusable food container | +5 |
| Purchase a single-use plastic bottle | 0 |
| Do not attend campus | 0 |

The proposed workflow is student ID scan → action verification → points awarded → reward redemption. The design rewards verified positive actions, not simply inactivity. Verification is a proposed mechanism, not a demonstrated implementation.

### LLM role

The product separates the fixed reward rules from language generation. The proposed Eco Assistant would:

- Give personalized suggestions based on recorded sustainable habits.
- Explain why actions receive points or zero points.
- Convert activity records into readable weekly progress summaries.

The LLM would not calculate or change reward points. The original prompts and generated responses are not included in this portfolio.

## Results and supporting evidence

The group produced a six-slide product concept presentation and a three-presenter script. The mock-up on slide 5 shows a student tapping an ID, selecting a reusable cup and receiving five EcoPoints. Its example dashboard displays 145 EcoPoints, 31 plastic items avoided and $5 campus credit. These are illustrative prototype values, not measured outcomes.

- [Activity outcomes](group-activity/activity-outcomes.md)
- [Group members](group-activity/group-members.md)
- [Discussion summary](group-activity/discussion-summary.md)
- [EcoReward presentation (PowerPoint)](screenshots/EcoReward_Presentation.pptx)
- [Presentation evidence index](screenshots/README.md)

## Observations and limitations

A key strength of the concept is linking rewards to positive, verifiable behaviour. Keeping the point calculation rule-based makes the reward logic predictable, while the LLM is intended to make feedback more accessible.

The concept still needs a reliable verification process; the script suggests staff confirmation or a check at the point of use. A live application, working ID integration, model evaluation and measured reduction in plastic waste are not evidenced by the supplied materials. The worksheet specifies a two-to-three-minute presentation; the supplied script is planned for approximately four-to-five minutes. Actual delivery duration is not documented.

## Learning outcomes and reflection

Through this group activity, I learned how Large Language Models can support creative solutions to everyday problems. Our group developed EcoReward to encourage university students to reduce single-use plastic through a reward system. I contributed to developing the idea, suggesting features, preparing the presentation and presenting the concept.

This activity helped me understand how LLMs can support brainstorming and product development. I also learned that not every part of a system needs an LLM. Fixed rules are more suitable for calculating reward points, while an LLM can provide personalised suggestions and explain a student's progress.

Working as a group helped me develop my teamwork, creative thinking and problem-solving skills. Overall, this practical gave me a better understanding of how LLMs can be applied to real-world challenges beyond text generation.

## Source materials

- Lab Sheet 2 — AI in everyday challenges, Group 6 brief (pages 2–3).
- EcoReward presentation (slides 1–6).
- EcoReward presentation script (three-presenter plan and delivery notes).
