import random
import nuke

def getBDcorners(node):
    # Calculate bounds for the backdrop node.
    bdX = min([node.xpos()])
    bdY = min([node.ypos()])
    bdW = max([node.xpos() + node.screenWidth()]) - bdX
    bdH = max([node.ypos() + node.screenHeight()]) - bdY

    #Calculate position of the four corners of the backdrop node
    TLcornerX = bdX
    TLcornerY = bdY

    TRcornerX = bdX + bdW
    TRcornerY = bdY

    BLcornerX = bdX
    BLcornerY = bdY + bdH

    BRcornerX = bdX + bdW
    BRcornerY = bdY + bdH

    bdCoords = [TLcornerX, TLcornerY, TRcornerX, TRcornerY, BLcornerX, BLcornerY, BRcornerX, BRcornerY]

    return bdCoords

def  getBDNode(myXpos, myYpos):

    for node in nuke.allNodes():

        if node.Class() == "BackdropNode":
            currentBDCoords = getBDcorners(node)

            if myXpos > currentBDCoords[0] and myXpos < currentBDCoords[2]:

                if myYpos > currentBDCoords[1] and myYpos < currentBDCoords[5]:
                    return node

BUTTON_FUNCTION = """
selNode = nuke.thisNode()

nodeDependecies = selNode.dependencies(nuke.INPUTS)
depName = nodeDependecies[0]['name'].getValue()
selNode['name'].setValue('SW_'+depName)

#create and position backdrop
selBDNode = nuke.createNode("BackdropNode")
selBDNode.knob('tile_color').setValue(16711935)
selBDNode.knob('xpos').setValue(selNode.xpos()-300)
selBDNode.knob('ypos').setValue(selNode.ypos()-200)
selBDNode.knob('bdwidth').setValue(500)
selBDNode.knob('bdheight').setValue(300)
selBDNode.knob('z_order').setValue(5)
print("BD created")

#create and position Dot
selDot = nuke.createNode("Dot")
selDot.knob('xpos').setValue(selNode.xpos()-200)
selDot.knob('ypos').setValue(selNode.ypos())
selDot.knob('label').setValue("Precomp")
selDot.knob('note_font_size').setValue(40)

#link switch to dot
selNode.setInput(1,selDot)

#activate precomp mode
selNode.knob('precomp').setValue(True)
 """

def addCheckPrecompKnob():

    try:

        mynode = nuke.thisNode()
        if mynode.Class() == "Switch":

            mynode.knob('which').setValue(1)

            tabKnob = nuke.Tab_Knob('precomp_tab', 'Precomp Mode')
            knob = nuke.Boolean_Knob('precomp', 'Switch Precomp')
            button = nuke.PyScript_Knob('precomp_button', 'Precomp SetUp', BUTTON_FUNCTION)
            sep = nuke.Text_Knob('','')
            buttonTitle = nuke.Text_Knob('Click to create the setup')
            checkTitle = nuke.Text_Knob('Activate to turn on the precomp mode')

            mynode.addKnob(tabKnob)
            mynode.addKnob(buttonTitle)
            mynode.addKnob(button)
            mynode.addKnob(checkTitle)
            mynode.addKnob(knob)

    except ValueError:
        nuke.message("Select a switch node")
        

def changeBDcolor():

    red = 4278190335
    green = 16711935

    try:

        mynode = nuke.thisNode()

        if mynode.Class() == "Switch":
            myXpos = mynode.xpos()
            myYpos = mynode.ypos()

            BDnode = getBDNode(myXpos, myYpos)

            try:

                BDname = BDnode['name'].getValue()
                swPrecompCheck = mynode.knob('precomp').value()
                bdLabel = nuke.toNode(BDname).knob('label')
                bdTileColor = nuke.toNode(BDname).knob('tile_color')

                if swPrecompCheck == True:
                    if nuke.toNode(BDname).knob('z_order').getValue() == 5:
                        bdLabel.setValue('Precomp')

                        nodeDependecies = mynode.dependencies(nuke.INPUTS)
                        depName = nodeDependecies[0]['name'].getValue()
                        mynode['name'].setValue('SW_'+depName)
                        nuke.toNode(BDname).knob('note_font_size').setValue(60)

                    if mynode.knob('which').getValue() == 0 or mynode.knob('disable').getValue() == True:
                        if bdLabel.getValue() == 'Precomp' or bdLabel.getValue() == 'precomp' or bdLabel.getValue() == 'PRECOMP':
                            if nuke.toNode(BDname).knob('z_order').getValue() == 5:
                                bdTileColor.setValue(red)

                    else:
                        if bdLabel.getValue() == 'Precomp' or bdLabel.getValue() == 'precomp' or bdLabel.getValue() == 'PRECOMP':
                            if nuke.toNode(BDname).knob('z_order').getValue() == 5:
                                bdTileColor.setValue(green)

                else:
                    if bdLabel.getValue() == 'Precomp' or bdLabel.getValue() == 'precomp' or bdLabel.getValue() == 'PRECOMP':
                        bdLabel.setValue('')
                    if bdTileColor.getValue() == green or bdTileColor.getValue() == red:
                        bdTileColor.setValue(random.randint(0, 99999999))

            except TypeError:
                print("Error in precomp switch node")

    except ValueError:
        print("No node selected")


def enablePrecompSwitch():

    for mynode in nuke.allNodes():
        if mynode.Class() == "Switch":
            myXpos = mynode.xpos()
            myYpos = mynode.ypos()
            BDnode = getBDNode(myXpos, myYpos)

            if BDnode != None and BDnode.knob('label').getValue() == 'Precomp':
                mynode.knob('disable').setValue(0)

            else:
                print("switch out of backdrop")

nuke.menu( 'Nuke' ).addCommand('Utilities/Enable Precomps', enablePrecompSwitch, 'Ctrl+Alt+B')

try:
    mynode = nuke.thisNode()
    mynode.knob('which')
    nuke.addKnobChanged(changeBDcolor, nodeClass = "Switch")
    nuke.addOnUserCreate(addCheckPrecompKnob, nodeClass ="Switch")

except ValueError:
    print("No node selected")
