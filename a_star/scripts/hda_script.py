import hou
import math
import sys
sys.path.append(r"C:\dev\rebelwayAppliedML\a_star\scripts")

from a_star import AStarPathFinding
  
def get_maze_from_grid():
    grid = hou.pwd().parm('grid_path').eval()
    geo = hou.node(grid).geometry()
    
    prims = geo.prims()
    num_rows = num_columns = int(math.sqrt(len(prims)))
    
    #Initialize the matrix
    grid_matrix = []
    
    # Populate the matrix
    for row in range(num_rows):
        new_row = []
        for col in range(num_columns):
            prim_index = row * num_columns + col
            prim = geo.prim(prim_index)
            color = prim.attribValue("Cd")
            new_row.append(1 if color == (1.0, 1.0, 1.0) else 0) 
        grid_matrix.append(new_row)
    
    return grid_matrix
    
def position_object(obj, row, col, cell_size=1):
    world_x = row * cell_size
    world_z = col * cell_size
    
    center = obj.parmTuple("t").eval()
    obj.parmTuple("t").set((world_x, 0, world_z))
    
    pos = (row, col)
    return pos
    
def solve_maze():

    main_char = hou.pwd().parm("main_char").evalAsNode()
    npc_size= hou.pwd().parm("npcs").eval()
    
    npcs = []
    for i in range(npc_size):
        npc_i = hou.pwd().parm("npc_{0}".format(i+1)).evalAsNode()
        npc_x = npc_i.parm("tx").eval()
        npc_z = npc_i.parm("tz").eval()
        npcs.append(position_object(npc_i, int(npc_x), int(npc_z)))
       
    main_char_x = main_char.parm("tx").eval()
    main_char_z = main_char.parm("tz").eval()
    start_pos = position_object(main_char, int(main_char_x), int(main_char_z))
    
    maze = get_maze_from_grid()
    print("")
    for row in maze:
        print(row)
    
    pathfinder = AStarPathFinding(maze, start_pos, npcs)
    path = pathfinder.find_path()
    
    if path:
        i = 0
        main_char_x_parm = main_char.parm("tx")
        main_char_x_parm.deleteAllKeyframes()
        main_char_z_parm = main_char.parm("tz")
        new_key_x = hou.Keyframe()
        for step in path:
            new_key_x = hou.Keyframe()
            new_key_x.setFrame(i)
            new_key_x.setValue(step[0])
            main_char_x_parm.setKeyframe(new_key_x)
            new_key_z = hou.Keyframe()
            new_key_z.setFrame(i)
            new_key_z.setValue(step[1])
            main_char_z_parm.setKeyframe(new_key_z)  
            i += 1
    else:
        print("No path found!")