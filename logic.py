import random
from PyQt6.QtWidgets import QButtonGroup, QAbstractButton

class AppLogic:

    def save_character(self, name: str, race: str, ec: str, hc: str, hl: str, ht: str, pChecked: list, sChecked: list) -> None:
        """Saves arguments into the text file characters.txt, and chooses randomly from selection if any
            choice is 'Random'

        :param name: name of the character (from name_edit QLineEdit).
        :param race: race of the character (from raceGroup QRadioButton group).
        :param ec: eye color of the character (from ecGroup QRadioButton group).
        :param hc: hair color of the character (from hcGroup QRadioButton group).
        :param hl: hair length of the character (from hlGroup QRadioButton group).
        :param ht: hair texture of the character (from htGroup QRadioButton group).
        :param pChecked: list of character's personalities (from pGroup QCheckBox group).
        :param sChecked: list of character's styles (from sGroup QCheckBox group).
        """
        print("saving character")

        if race == "Random":
            race = random.choice(["witch", "vampire","ghost","elf","demon","human","werewolf","zombie","dwarf","angel"])
        if ec == "Random":
            ec = random.choice(["blue", "green", "black", "purple", "brown", "grey", "red", "pink"])
        if hc == "Random":
            hc = random.choice(["blonde", "white", "black", "colored", "brown", "grey", "red"])
        if hl == "Random":
            hl = random.choice(["long", "medium", "short"])
        if ht == "Random":
            ht = random.choice(["straight", "wavy", "curly"])


        traits = ["Kind", "Shy", "Loud", "Rude", "Mysterious", "Sassy", "Bubbly", "Anxious", "Calm", "Confident"]
        for index,personality in enumerate(pChecked):
            if personality != "Random":
                traits.remove(pChecked[index]) #removes nonrandom traits from list so randoms arent set to it
        for index,personality in enumerate(pChecked):
            if personality == "Random":
                pChecked[index] = random.choice(traits)
                traits.remove(pChecked[index]) #to avoid repeats



        styles = ["Punk", "Grunge","Antique","Cyberpunk","Scene","Minimalist","Masculine","Feminine","Goth","Emo"]
        for index,style in enumerate(sChecked):
            if style != "Random":
                styles.remove(sChecked[index])
        for index, style in enumerate(sChecked):
            if style == "Random":
                sChecked[index] = random.choice(styles)
                styles.remove(sChecked[index])


        file = open("characters.txt", "a", newline="")
        file.write(f"\n{name.upper()}\nrace: {race.lower()}\neyes: {ec.lower()}\nhair: {hl.lower()}, {ht.lower()} and {hc.lower()}\npersonality: {pChecked[0].lower()}, {pChecked[1].lower()}, {pChecked[2].lower()}\nstyle: {sChecked[0].lower()}, {sChecked[1].lower()}")
        file.write(f"\n_______________________________________________")
        file.close()

    def validate_name(self, name: str) -> bool:
        """
            Checks to see if name_edit input is valid (not empty).

        :param name: QLineEdit input from name_edit.
        :return: returns True if name is valid, else returns False
        """
        if name.strip() == "":
            return False
        return True
    def validate_radiobutton(self, group: QButtonGroup) -> bool:
        """
            Checks to see if the QRadioButton group has a checked button.

        :param group: the QRadioButton group (ex: ecGroup, hcGroup, hlGroup, etc.)
        :return: returns True if group has selection, else returns False.
        """
        if group.checkedButton() is None:
            return False
        return True

    def random_selected(self, selectedButtons: list[str], max: int) -> bool:
        """Checks if 'Random' is in list of selected buttons, and fills selected button requirement
            with 'Random' if not enough buttons selected and at least one 'Random' is selected.
        :param selectedButtons: list of selected buttons.
        :param max: required number of buttons in list. (3 for pGroup, 2 for sGroup)
        :return: True if random is in list, else returns False.
        """
        if "Random" in selectedButtons and len(selectedButtons) <= max:
            if max == 3:

                if len(selectedButtons) == 1:
                    selectedButtons.append("Random")
                    selectedButtons.append("Random")

                if len(selectedButtons) == 2:
                    selectedButtons.append("Random")

            if max == 2:
                if len(selectedButtons) == 1:
                    selectedButtons.append("Random")
            return True
        return False

    def return_checked(self, buttons: list[QAbstractButton]) -> list[str]:
        """Loops through list of buttons to find the ones that are selected, and puts selected button
            text into a list that is returned.

        :param buttons: list of groups buttons.
        :return: checkedButtons, a list of the checked buttons text.
        """
        checkedButtons = []
        for button in buttons:
            if button.isChecked():
                checkedButtons.append(button.text())
        return checkedButtons

