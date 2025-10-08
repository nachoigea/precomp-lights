# precomp-lights
Tool to add a customization to Switch nodes that adds a new tab with a "Precomp" mode.

This mode allows to identify which Switch nodes are working in prerender setups so that the user can easily track them in the nodegraph.

The main feature of this tool is that it allows the user to create a backdrop that changes color depending on the input it is receiving. When the Switch node is receiving the information from the prerender read node the color of the backdrop is set to green, if the Switch node  gets the information from the comp stream the color of the backdrop turns to red

<img width="3840" height="864" alt="comparison" src="https://github.com/user-attachments/assets/1ac88687-24a7-4b04-bf11-33ed0a97d8b1" />

This tool also features a panel that lists all the existings precomp setups and allows to enable or disable them

<img width="3840" height="1766" alt="panel" src="https://github.com/user-attachments/assets/70f944ab-9302-45d4-9230-b2d1b6ef3388" />


## Installation

To install it download the files `precompPanel.py` and `precomp_backdrop.py` and place them in your .nuke folder. Then add the following lines.

### To your menu.py

`import precomp_backdrop`

`import precompPanel`
