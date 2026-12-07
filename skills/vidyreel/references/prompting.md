# Writing a film from pictures, recordings and words

Write a brief someone could picture and hear on the first read. Use the customer's language. Keep their exact words in the original language wherever they matter. The goal is a usable `intent.md` in natural prose. The headings below are for the agent. A customer can start with a single sentence.

Read [What the film is for](purposes.md) first. It covers what to ask for each kind of film, how to choose people from a photo, how to describe a song and which looks customers ask for. This guide covers how to write the brief once you know those things.

## Start with the film

Find the moment the audience should remember. A request like “Make the photograph feel alive” might mean bringing the people in it to life, starting from that exact composition, or showing the print itself in someone's hand. If the distinction changes the film and the request gives no clue, ask one short question. Otherwise make a reasonable creative choice and mention any significant assumption when presenting the brief.

Keep the requested length, orientation, audience and ending. A short idea can stay short. Expand where the customer wants direction. Leave the shots, the cuts, the timing of each clip and other technical decisions to VidyReel.

## Give each reference a job

Check the selected files in [the film workspace](workspace.md). Use their exact filenames in the brief. Identify what comes from each source, what may change and where it matters. Describe only features you can verify or the customer has identified. If a file is missing or unreadable, flag that before relying on it.

| What the customer means | How to express it |
|---|---|
| Keep a person's identity | “Mina is the woman on the left in family.jpg. Keep her cropped hair, round glasses and red scarf throughout.” |
| Use one feature from a second picture | “Give Mina the blue coat from coat.jpg. Keep the red scarf over it.” |
| Reuse a location | “Use the tiled counter and high window in bakery.jpg. Keep the window on the cashier's left when we return at dusk.” |
| Borrow a look | “Take only the amber light and grain from evening.jpg. The action stays in the bakery.” |
| Start from a composition | “Open with the same view as doorway.jpg. Hold it until the curtain moves, then follow Mina through the door.” |
| Show the original picture | “End on the complete, uncropped family.jpg as a still photograph. Keep everyone in their original position.” |

One group photo can supply several people. Identify each once by position and a visible feature, then use the same names throughout. When only some of the people belong in the film, say plainly who is left out. A character with no photo is described once in words, with their age, build, hair, clothes and one mark that is easy to spot. If several files show one person, say which one controls each feature. Keep people, clothing and props distinct. A new pose, location or expression can change while identity stays consistent.

A file selected for style should contribute only the requested qualities. Avoid introducing its people, setting or lettering by accident. When a photograph supplies the first or last view, describe the movement away from it or the action that leads into it. When both ends are specified, explain what happens between them.

## Write what happens in viewing order

Describe the opening image, the action that changes it and the final image. For each important turn, give enough detail to follow who is present, where they stand, what moves, what they hear and how they react. Carry the result forward. A gate opened in one moment stays open until somebody closes it.

- Use visible actions for emotions. “She hears the second knock, stops folding the letter and smooths the same crease twice” gives the actor more to do than “she feels anxious”.
- Describe the intended cast directly. “Mina is alone behind the counter” keeps the scene easy to picture. Preserve the customer's explicit exclusions.
- Say what the audience must be able to see, and leave how to film it to VidyReel. “We need to see the flour on her sleeve. When the shop lights come on, we see the crowd waiting outside.” Keep a camera or framing direction only when the customer asked for it. For dialogue, say who speaks and how the listener reacts.
- Mark important timing in ordinary language, such as “on the second bell” or “when the chorus begins”. Keep supplied timestamps. Allow time for speech, pauses and reading. If the exact script cannot fit, explain the conflict and ask which constraint may change.

## Decide what the audience hears

For every selected recording, state whether the listener should hear the original, a particular passage, or a new performance inspired by it. The selected file's role and the written direction should agree. For a voice sample, choose “Let VidyReel decide” and state whose voice it guides and which qualities to borrow. For a request to use a song only as inspiration, choose “Mood to follow”.

| Intended use | Example direction |
|---|---|
| Original soundtrack | “Play recital.wav from beginning to end, unchanged. Follow the performance with the pictures. Keep this as the only audio.” |
| Original excerpt | “Use the two chimes from 00:08 to 00:11 of bells.wav as the door opens. Let the second ring fade into the room.” |
| Voice reference | “Use June's warm, measured delivery in june.wav as a guide for her new line. The sample words stay out of the film.” |
| Musical inspiration | “Borrow the gentle pulse of demo.mp3 for a new instrumental. Leave the recording itself out.” |
| Continuous background music | “Start piano.wav as the gate opens. Keep the same performance flowing through the scene changes, lower it under speech and fade out before the title.” |

For a new song, describe who it is for, what it should say and how it should feel. Write lyrics into the film only when the customer supplied them, and then keep them unchanged in `script.md`.

Tie physical sounds to their sources and moments. Keep the sound heard by the characters separate from music for the audience. For example, a radio grows faint as the door shuts while a piano theme continues across the cut. Respect silence, no music, no narration and other explicit sound choices. If a complete soundtrack must stay untouched, avoid adding anything over it.

## Separate speech, screen text and directions

- Give each line to a named speaker. Quote the line once, describe delivery outside the quotation and show what happens in the pause. Identify narration, off-camera speech and singing when needed. Keep directions and summaries out of the spoken words.
- For visible writing, quote the exact copy and identify its location, timing and behavior. Preserve case, spelling, punctuation, line breaks and language. Distinguish a shop sign, a subtitle and a final title. State whether the words are also spoken. Keep other surfaces plain when incidental writing would distract.
- If a title changes, specify each state in order. If it is typed, give the final wording and describe the reveal. Use a quiet background and room around the lettering. Ask for missing names, dates or essential wording rather than inventing them.
- For long narration, dialogue, a letter or lyrics, keep the full text in `script.md` or `script.txt`, select it as a script and state which passages must be followed exactly. A short brief with a script beside it is easier for the customer to read and correct than one long brief. A shot list or detailed prompt the customer wrote goes in the script file unchanged, and the brief says what must never change. Keep the brief within 12,000 Unicode code points including whitespace. Get agreement before moving or shortening approved writing. Never truncate.

## Worked example with several references

The customer wants a vertical invitation featuring two sisters, a bakery and a familiar voice. The files and details below are illustrative.

> Make a warm, half-minute invitation for the bakery's first morning back. In sisters.jpg, Mina is on the left in round glasses and Jo is on the right with a long braid. Keep both recognisable. Give them matching white aprons. Use bakery.jpg for the counter, the blue door and the window beside it. Take only the soft amber colours from postcard.jpg.
>
> Open on the empty shop from the same angle as bakery.jpg. The blue door swings inward. Its little brass bell rings twice. Jo sets a tray of bread on the counter. Mina reaches for the largest loaf, but Jo slides it just out of reach.
>
> We see Mina's face as she raises an eyebrow. Use mina.wav for the rhythm and warmth of her voice. Her only line, spoken once with a smile, is “¿Y el mío?” Jo answers with a grin and hands her the loaf. Leave a beat for their laughter.
>
> Bring in the original piano.wav when the tray touches the counter. Keep it soft under Mina's line and let it end as we return to the open blue door. Hold the words “Saturday, 8 am” in large cream letters against the blue door. The title is silent.

## Short example without files

> Follow one raindrop from a leaf into a puddle. Its reflection becomes a cloud, and the same drop lands back on the leaf. Make the world look like layers of cut paper. Let us hear the small tap on the leaf and the deeper plop in the puddle. No speech, music or writing.

## Revise and check

For a revision, read the current brief and selections first. Identify the exact moment to change and what stays untouched. For example, “Keep the sisters, their exchange and the piano. Replace only the final title with ‘Sunday, 9 am’. Keep it silent.” Preserve the original when a separate version is requested.

Before saving, match every named file to the selection and check for unused or conflicting references. Confirm the same people keep their names and voices, actions connect, and exact lines and titles are distinct. Resolve incompatible directions with the customer. Check that the brief and the script name no video or music model and use no model's prompt format, unless the customer wrote those words. Keep this review out of the brief. A written request for exact likeness, lettering or audio is a creative requirement. Only the finished film can show whether it was met.
