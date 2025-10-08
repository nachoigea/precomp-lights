import nuke
import PySide2.QtCore as QtCore
import PySide2.QtWidgets as QtWidgets
import PySide2.QtGui as QtGui
from PySide2.QtCore import Qt

#import nukescripts

import precomp_backdrop as pcbd

import functools

class precompPanel(QtWidgets.QWidget):
    def __init__(self, parent=None):
        QtWidgets.QWidget.__init__(self, parent)

        nuke.precomp_panel = self

        self.setWindowFlags(Qt.WindowStaysOnTopHint)

        self.switchPrecompNodes = self.findPrecompSwitch()
        self.listSwitchNodeNames =  list(self.switchPrecompNodes.keys())
        self.layout = QtWidgets.QVBoxLayout()
        self.tableWidget = QtWidgets.QTableWidget(len(self.switchPrecompNodes)+1, 1)
        self.updatedButton = QtWidgets.QPushButton("Update")
        self.introLabel = QtWidgets.QLabel("List of all the precomp switches")
        self.buttonLabel = QtWidgets.QLabel("Press to update the state of the precomps")

        self.layout.addWidget(self.buttonLabel)
        self.layout.addWidget(self.updatedButton)
        self.layout.addWidget(self.introLabel)
        self.layout.addWidget(self.tableWidget)

        self.tableWidget.horizontalHeader().setStretchLastSection(True)

        for row in range(len(self.listSwitchNodeNames)):
            self.name = self.listSwitchNodeNames[row].knob('name').getValue()

            for col in range(1):
                self.item = QtWidgets.QTableWidgetItem(self.name)
                self.item.setFlags(Qt.ItemFlag.ItemIsUserCheckable | Qt.ItemFlag.ItemIsEnabled)
                self.item.setTextAlignment(Qt.AlignCenter)
                
                if self.switchPrecompNodes.get(self.listSwitchNodeNames[row]) == 0:
                    self.item.setBackground(QtGui.QColor(0,100,0))

                elif self.switchPrecompNodes.get(self.listSwitchNodeNames[row]) == 1:
                    self.item.setBackground(QtGui.QColor(100,0,0))

                self.tableWidget.setItem(row,col,self.item)
                
        self.setLayout(self.layout)

        self.tableWidget.cellPressed.connect(lambda : self.checkItemWidget(self.tableWidget))
        self.updatedButton.clicked.connect(lambda : self.populatePanel(self.tableWidget, self.layout))


    def populatePanel(self, tableWidget=None, layout=None):
        self.switchPrecompNodes = self.findPrecompSwitch()
        self.listSwitchNodeNames =  list(self.switchPrecompNodes.keys())

        if not tableWidget:
            tableWidget = QtWidgets.QTableWidget(len(self.switchPrecompNodes)+1, 1)

        if not layout:
            layout = QtWidgets.QVBoxLayout()

        tableWidget.horizontalHeader().setStretchLastSection(True)
        self.updateSwitchRows(tableWidget)

        layout.addWidget(tableWidget)

        for row in range(len(self.listSwitchNodeNames)):
            self.name = self.listSwitchNodeNames[row].knob('name').getValue()
            
            for col in range(1):
                self.item = QtWidgets.QTableWidgetItem(self.name)
                self.item.setFlags(Qt.ItemFlag.ItemIsUserCheckable | Qt.ItemFlag.ItemIsEnabled)
                self.item.setTextAlignment(Qt.AlignCenter)

                if self.switchPrecompNodes.get(self.listSwitchNodeNames[row]) == 0:
                    self.item.setBackground(QtGui.QColor(0,100,0))
                    
                elif self.switchPrecompNodes.get(self.listSwitchNodeNames[row]) == 1:
                    self.item.setBackground(QtGui.QColor(100,0,0))
                    
                tableWidget.setItem(row,col,self.item)

        self.setLayout(layout)

    def updateSwitchRows(self, tableWidget):

        self.switchPrecompNodes = self.findPrecompSwitch()
        self.listSwitchNodeNames =  list(self.switchPrecompNodes.keys())

        rowNumber = tableWidget.rowCount()
        newRowNumber = len(self.listSwitchNodeNames)
        rowsToAdd = newRowNumber - rowNumber
        
        if rowNumber == 0:
            tableWidget.insertRow(rowsToAdd)

        else:
            if rowsToAdd > 0:

                while rowsToAdd > 0:
                    tableWidget.insertRow(1)
                    rowsToAdd = rowsToAdd - 1


            elif rowsToAdd < 0:

                while rowsToAdd < 0:

                    if newRowNumber > 1:
                        tableWidget.removeRow(0)
                        rowsToAdd = rowsToAdd +1

                    else:
                        tableWidget.clear()
                        rowsToAdd = rowsToAdd +1

    def checkItemWidget(self,table):

        row = table.currentRow()
        column = table.currentColumn()
        itemNode = table.item(row,column)
        itemText = itemNode.text()
        cellNode = nuke.toNode(itemText)

        if itemNode.background() == QtGui.QColor(100,0,0):
            itemNode.setBackground(QtGui.QColor(0,100,0))
            cellNode.knob('disable').setValue(0)

        else:
            itemNode.setBackground(QtGui.QColor(100,0,0))
            cellNode.knob('disable').setValue(1)

        checkedCells = table.currentItem()

    def findPrecompSwitch(self):

        switchDict = {}

        for mynode in nuke.allNodes():

            if mynode.Class() == "Switch":
                myXpos = mynode.xpos()
                myYpos = mynode.ypos()
                BDnode = pcbd.getBDNode(myXpos, myYpos)

                if BDnode != None and BDnode.knob('label').getValue() == 'Precomp':

                    knobDisSwitch = mynode.knob('disable').getValue()
                    switchDict[mynode] = int(knobDisSwitch)


                else:
                    print("switch out of backdrop")
        
        return switchDict

#nukescripts.registerWidgetAsPanel('precompPanel', 'Precomp Panel', 'uk.co.thefoundry.precompPanel')
nuke.menu( 'Nuke' ).addCommand('Precomp Panel', lambda: precompPanel().show(), 'Alt+Shift+d')
