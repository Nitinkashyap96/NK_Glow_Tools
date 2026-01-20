#                            # #######################################                          #
#                            #                                       #                          #
#                            #            Author: Nitin Kashyap      #                          #
#                            #                                       #                          #
#                            # #######################################                          #
#                                                                                               #
#                            # Created by: Nitin Nitinkashyap                                   #
# -------------------------- #         NK_SimpleExpoGlow      ----------------------------------#  


"""
======================================================================================
# Tool Name      : <NK_SimpleExpoGlow>
# Version        : 1.0.0
#
# Author         : Nitin Kashyap
# Contact        : <<github >>"https://github.com/Nitinkashyap96/ViewerToggle-for-in_Nuke" 
"""

__title__ = 'NK_SimpleExpoGlow'
__version__ = "1.0.0"
__author__ = "Nitin Kashyap"
__release_date__ = 'Jan, 20 2026'
__license__ = 'MIT'





import nuke
import os
import datetime


version= "v1.0.0"
update_date= "20 Jan 2026"


NK_tools = nuke.toolbar("Nodes").addMenu("NK_tools", icon="NK_SimpleExpoGlow.png")
NK_tools.addCommand("NK_SimpleExpoGlow3", "nuke.createNode(\"NK_SimpleExpoGlow3\")", icon="NK_SimpleExpoGlow.png")


license ="Copyright (C) 2025 by Nitin Kashyap,All rights reserved."
nuke.tprint(f"NK_SimpleExpoGlow {version},  build  {update_date}. \n{license}")