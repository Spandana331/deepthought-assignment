# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([🌙 START\nWarm greeting]) --> A1_OPEN

    subgraph AXIS1 ["AXIS 1: Locus — Victim vs Victor"]
        A1_OPEN[❓ A1_OPEN\nOne word for today?\nProductive / Tough / Mixed / Frustrating]
        A1_D1{D1\nPositive or Negative?}
        A1_Q_AGENCY_HIGH[❓ A1_Q_AGENCY_HIGH\nWhen things worked — what made it happen?\nPrepared / Adapted / Luck-people / Luck-timing]
        A1_Q_AGENCY_LOW[❓ A1_Q_AGENCY_LOW\nWhen things got hard — first instinct?\nControl / Push / Wait / Stuck]
        A1_D2{D2\nAxis1 tally so far?}
        A1_Q_CHOICE[❓ A1_Q_CHOICE\nDeliberate choice you made today?\nResponse / Persist / Help / Unsure]
        A1_Q_MOMENT[❓ A1_Q_MOMENT\nSmall moment of influence?\nYes / Maybe / No / Reflect]
        A1_D3{D3\nAxis1 final tally}
        A1_R_INTERNAL[💡 A1_R_INTERNAL\nYou stayed in the driver's seat...]
        A1_R_EXTERNAL[💡 A1_R_EXTERNAL\nYour attention went outward today...]
    end

    BRIDGE_1_2([🌉 BRIDGE 1→2\nNow let's look at what you gave])

    subgraph AXIS2 ["AXIS 2: Orientation — Contribution vs Entitlement"]
        A2_OPEN[❓ A2_OPEN\nHow did you show up in an interaction?\nHelped / Taught / Unnoticed / Fairshare]
        A2_D1{D4\nPositive or Negative start?}
        A2_Q_CONT_HIGH[❓ A2_Q_CONT_HIGH\nMotivation behind your contribution?\nGenuine / Noticed / Team / Instinct]
        A2_Q_ENT_HIGH[❓ A2_Q_ENT_HIGH\nWhat took mental energy?\nInput-tracked / Team-needs / Compare / Just-work]
        A2_D2{D5\nAxis2 tally so far?}
        A2_Q_DEPTH[❓ A2_Q_DEPTH\nSomething you did — nobody will credit you?\nYes / Maybe / Visible / Unaware]
        A2_Q_NOTICE[❓ A2_Q_NOTICE\nVersion of yourself you'd respect focuses on...?\nMatters / Known / Better / Recognized]
        A2_D3{D6\nAxis2 final tally}
        A2_R_CONTRIBUTION[💡 A2_R_CONTRIBUTION\nYou leaned toward giving...]
        A2_R_ENTITLEMENT[💡 A2_R_ENTITLEMENT\nSome energy went to tracking...]
    end

    BRIDGE_2_3([🌉 BRIDGE 2→3\nNow let's look at who you had in mind])

    subgraph AXIS3 ["AXIS 3: Radius — Self-Centric vs Altrocentric"]
        A3_OPEN[❓ A3_OPEN\nWho comes to mind first?\nJust-me / Team / Colleague / External]
        A3_D1{D7\nSelf or Other?}
        A3_Q_AWARE[❓ A3_Q_AWARE\nDid you act with them in mind?\nYes-deliberate / Yes-implicit / Not-really / Unsure]
        A3_Q_WIDEN[❓ A3_Q_WIDEN\nHow did today affect someone else?\nNot-thought / Noticed-hard / Made-easier / Own-lane]
        A3_D2{D8\nAxis3 tally so far?}
        A3_Q_TRANSCEND[❓ A3_Q_TRANSCEND\nBeyond your task list — what did you contribute?\nTeammate / Team-progress / Serves / Hard-trace]
        A3_Q_RIPPLE[❓ A3_Q_RIPPLE\nRipple of your work today?\nSaves-time / Removes-block / Team-cares / No-trace]
        A3_D3{D9\nAxis3 final tally}
        A3_R_ALTROCENTRIC[💡 A3_R_ALTROCENTRIC\nYou held a wider frame today...]
        A3_R_SELFCENTRIC[💡 A3_R_SELFCENTRIC\nToday your frame was mostly your own...]
    end

    SUMMARY([📋 SUMMARY\nPersonalized 3-axis reflection])
    END([🌙 END\nRest well. See you tomorrow.])

    A1_OPEN --> A1_D1
    A1_D1 -- Productive/Mixed --> A1_Q_AGENCY_HIGH
    A1_D1 -- Tough/Frustrating --> A1_Q_AGENCY_LOW
    A1_Q_AGENCY_HIGH --> A1_D2
    A1_Q_AGENCY_LOW --> A1_D2
    A1_D2 -- Internal ≥ External --> A1_Q_CHOICE
    A1_D2 -- External > Internal --> A1_Q_MOMENT
    A1_Q_CHOICE --> A1_D3
    A1_Q_MOMENT --> A1_D3
    A1_D3 -- Internal dominant --> A1_R_INTERNAL
    A1_D3 -- External dominant --> A1_R_EXTERNAL
    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2

    BRIDGE_1_2 --> A2_OPEN
    A2_OPEN --> A2_D1
    A2_D1 -- Helped/Taught --> A2_Q_CONT_HIGH
    A2_D1 -- Unnoticed/Fairshare --> A2_Q_ENT_HIGH
    A2_Q_CONT_HIGH --> A2_D2
    A2_Q_ENT_HIGH --> A2_D2
    A2_D2 -- Contribution ≥ Entitlement --> A2_Q_DEPTH
    A2_D2 -- Entitlement > Contribution --> A2_Q_NOTICE
    A2_Q_DEPTH --> A2_D3
    A2_Q_NOTICE --> A2_D3
    A2_D3 -- Contribution dominant --> A2_R_CONTRIBUTION
    A2_D3 -- Entitlement dominant --> A2_R_ENTITLEMENT
    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    BRIDGE_2_3 --> A3_OPEN
    A3_OPEN --> A3_D1
    A3_D1 -- Team/Colleague/External --> A3_Q_AWARE
    A3_D1 -- Just-me --> A3_Q_WIDEN
    A3_Q_AWARE --> A3_D2
    A3_Q_WIDEN --> A3_D2
    A3_D2 -- Altrocentric ≥ Selfcentric --> A3_Q_TRANSCEND
    A3_D2 -- Selfcentric > Altrocentric --> A3_Q_RIPPLE
    A3_Q_TRANSCEND --> A3_D3
    A3_Q_RIPPLE --> A3_D3
    A3_D3 -- Altrocentric dominant --> A3_R_ALTROCENTRIC
    A3_D3 -- Selfcentric dominant --> A3_R_SELFCENTRIC
    A3_R_ALTROCENTRIC --> SUMMARY
    A3_R_SELFCENTRIC --> SUMMARY
    SUMMARY --> END

    style START fill:#1a1a2e,color:#e0e0ff,stroke:#7b68ee
    style END fill:#1a1a2e,color:#e0e0ff,stroke:#7b68ee
    style BRIDGE_1_2 fill:#16213e,color:#90caf9,stroke:#42a5f5
    style BRIDGE_2_3 fill:#16213e,color:#90caf9,stroke:#42a5f5
    style SUMMARY fill:#0d3b66,color:#ffffff,stroke:#42a5f5
    style A1_R_INTERNAL fill:#1b5e20,color:#c8e6c9,stroke:#4caf50
    style A1_R_EXTERNAL fill:#4a148c,color:#e1bee7,stroke:#9c27b0
    style A2_R_CONTRIBUTION fill:#1b5e20,color:#c8e6c9,stroke:#4caf50
    style A2_R_ENTITLEMENT fill:#4a148c,color:#e1bee7,stroke:#9c27b0
    style A3_R_ALTROCENTRIC fill:#1b5e20,color:#c8e6c9,stroke:#4caf50
    style A3_R_SELFCENTRIC fill:#4a148c,color:#e1bee7,stroke:#9c27b0
```

## Node Count Summary

| Node Type | Count | Nodes |
|-----------|-------|-------|
| start | 1 | START |
| end | 1 | END |
| question | 12 | A1_OPEN, A1_Q_AGENCY_HIGH, A1_Q_AGENCY_LOW, A1_Q_CHOICE, A1_Q_MOMENT, A2_OPEN, A2_Q_CONT_HIGH, A2_Q_ENT_HIGH, A2_Q_DEPTH, A2_Q_NOTICE, A3_OPEN, A3_Q_AWARE, A3_Q_WIDEN, A3_Q_TRANSCEND, A3_Q_RIPPLE |
| decision | 9 | A1_D1, A1_D2, A1_D3, A2_D1, A2_D2, A2_D3, A3_D1, A3_D2, A3_D3 |
| reflection | 6 | A1_R_INTERNAL, A1_R_EXTERNAL, A2_R_CONTRIBUTION, A2_R_ENTITLEMENT, A3_R_ALTROCENTRIC, A3_R_SELFCENTRIC |
| bridge | 2 | BRIDGE_1_2, BRIDGE_2_3 |
| summary | 1 | SUMMARY |
| **Total** | **33** | — |

**Minimum requirement was 25+ nodes. This tree has 33.**