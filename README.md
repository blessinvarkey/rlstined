# rlstined: The Bhangarh House

rlstined is an Streamlit-based interactive narrative game that engages users in a choose-your-own-adventure style experience. The game dynamically presents story nodes and user choices that influence the direction of the narrative.Check out [this link](https://rlstined.streamlit.app/) to try the game. Follow the on-screen prompts and make choices by clicking the buttons to navigate through the story.

## Features
- Dynamic story progression based on user choices.
- Multiple endings based on decisions made throughout the game.
- Rich storytelling combined with images to enhance the immersive experience.

## Code Structure
- app.py: The main Python script that launches the Streamlit app and handles the game logic.
- images/: Directory containing images displayed throughout the game.
- Additional modules and assets as needed for project expansion.

## Contributing
Feel free to contribute to _The Bhangarh House_ project! You can also reach out to me at blessinvarkey[at]gmail[dot]com for any queries. 

## License
This project is licensed under the MIT License.


## Mobile edition

The mobile edition preserves the original illustrations and manuscript, restores
unreachable and duplicate branches, and adds a responsive story reader, optional
procedural ambience, resume and an ending collection saved on the device.

- Hosted Streamlit entry point: https://rlstined.streamlit.app/
- Static reader: serve the repository root with any static web server.
- Regenerate `story-data.js` with `python scripts/build_story.py` after editing
  the original manuscript. The generator validates reachable scenes, choice
  destinations and illustration files. If an exact illustration is missing,
  it uses a related existing illustration and marks it as reused.
- The original story is interactive fiction, not a factual account of Bhangarh.

### Unwritten paths

In the mobile reader, original authored choices remain available. Each scene also offers a changing context-sensitive suggestion and a text input for a player's own action. A browser-local procedural fiction engine categorizes actions, creates new passages and endings, and saves them with the player's existing progress. It does not call a language model or transmit typed actions to an API. Only discovered endings are shown.
