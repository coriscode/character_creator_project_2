from PyQt6.QtWidgets import QMainWindow
from logic import AppLogic
from ui.createCharacter import Ui_CreateCharacter #ACCIDENTAL CAPITALIZATION
from ui.menu import Ui_mainWindow #forgot to name menu
import os
#name = name
#ecGroup = eye color radiobuttons
#hcGroup = hair color radiobuttons
#hlGroup = hair length radiobuttons
#htGroup = hair texture radiobuttons
#pGroup = personality checkbuttons (can choose 3)
#sGroup = style checkbuttons (can choose 2)


#NOTE: I used AI to help find pyqt methods, such as "setCurrentIndex()", "checkedButton()", "setText()"
#also asked it questions about correctly type hinting and docstrings
class MenuWindow(QMainWindow):
    def __init__(self):
        """Initializes the main window."""
        super().__init__()

        self.ui = Ui_mainWindow()
        self.ui.setupUi(self)

        self.createCharacter = None
        self.charactersView = None
        self.ui.pushButton.clicked.connect(self.open_create_characters)
        self.ui.pushButton_2.clicked.connect( #opens characters.txt when the edit/view button is pressed.
            lambda: os.startfile("characters.txt")
        )

    def open_create_characters(self):
        """Opens the create characters window."""
        self.createCharacters = CreateCharacters()
        self.createCharacters.show()



class CreateCharacters(QMainWindow):
    def __init__(self) -> None:
        """Initializes the create characters window."""
        super().__init__()

        self.ui = Ui_CreateCharacter()
        self.ui.setupUi(self)


        self.logic = AppLogic()
        self.ui.next_2.clicked.connect(self.next_2_press)
        self.ui.next_3.clicked.connect(self.next_3_press)
        self.ui.next_4.clicked.connect(self.next_4_press)
        self.ui.next_5.clicked.connect(self.next_5_press)
        self.ui.next_6.clicked.connect(self.next_6_press)
        self.ui.next_7.clicked.connect(self.next_7_press)
        self.ui.finish.clicked.connect(self.finish_press)

        self.checkedP = [] #stores list of checked personality boxes
        self.checkedS = [] #stores list of checked personality boxes


    def next_2_press(self) -> None:
        """Checks to see if name_edit is empty before going to the next page."""
        if self.logic.validate_name(self.ui.name_edit.text()):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Give your character a name~!")
            self.ui.error.show()


    def next_3_press(self) -> None:
        """Checks to see if a raceGroup radio button is selected before going to the next page."""
        if self.logic.validate_radiobutton(self.ui.raceGroup):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Select a race~!")
            self.ui.error.show()

    def next_4_press(self) -> None:
        """Checks to see if a ecGroup radio button is selected before going to the next page."""
        if self.logic.validate_radiobutton(self.ui.ecGroup):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Select an eyecolor~!")
            self.ui.error.show()
    def next_5_press(self) -> None:
        """Checks to see if a hcGroup radio button is selected before going to the next page."""
        if self.logic.validate_radiobutton(self.ui.hcGroup):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Select a hair color~!")
            self.ui.error.show()
    def next_6_press(self) -> None:
        """Checks to see if a hlGroup radio button is selected before going to the next page."""
        if self.logic.validate_radiobutton(self.ui.hlGroup) and self.logic.validate_radiobutton(self.ui.htGroup):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Select hair length and texture~!")
            self.ui.error.show()

    def next_7_press(self) -> None:
        """Goes to next page if style selections == 3 or Random is selected."""
        self.checkedP = self.logic.return_checked(self.ui.pGroup.buttons())
        if len(self.checkedP) == 3 or self.logic.random_selected(self.checkedP, 3):
            self.ui.error.hide()
            self.ui.stackedWidget.setCurrentIndex(self.ui.stackedWidget.currentIndex() + 1)
        else:
            self.ui.error.setText("Choose 3 or click random!")
            self.ui.error.show()

    def finish_press(self) -> None:
        """Saves character selections to character.txt if style selections == 2 or Random is selected. """
        print("finish_press pressed")
        self.checkedS = self.logic.return_checked(self.ui.sGroup.buttons()) #gets checked buttons in sGroup

        if len(self.checkedS) == 2 or self.logic.random_selected(self.checkedS, 2):
            self.logic.save_character(self.ui.name_edit.text(), self.ui.raceGroup.checkedButton().text(), self.ui.ecGroup.checkedButton().text(),
                                      self.ui.hcGroup.checkedButton().text(), self.ui.hlGroup.checkedButton().text(),
                                      self.ui.htGroup.checkedButton().text(), self.checkedP, self.checkedS)
            self.ui.error.setText("Character saved successfully!")
            self.ui.error.show()
        else:
            self.ui.error.setText("Choose 2 or click random!")
            self.ui.error.show()

