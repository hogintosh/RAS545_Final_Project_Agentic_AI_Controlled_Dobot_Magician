import numpy as np

WORKING_DIR = "."

block_height = -45

default_port="/dev/tty.usbmodem21401"

#  3x3 affine matrix for pixel -> robot (X,Y)
M = np.array([
     [6.00650232e-03 ,-4.84214952e-01,  4.073329e+02], #380 dobot x towards you 
     [-4.69079919e-01  ,3.74996755e-03,  1.6749575e+02] #155 dobot y to the right most part
], dtype=np.float64)
                 
z_above = 100           # safe travel height (e.g. 100)
z_table = -58.24           # Z at table contact
block_height_mm = 10   # block physical thickness
block_length_mm = 10   # block physical length
stack_delta_mm = 4    # extra height when stacking (to avoid collision)
side_offset_mm = 15    # extra XY gap when placing beside

capture_wait_time = 4
camera_index = 0