import svg
import math
from random import choices
from random import randint

TRI_HEIGHT = 12
TRI_WIDTH = 2*TRI_HEIGHT /math.sqrt(3) # width belonging to the height; approximately 14
HEIGHT = 4 # height of the produced image in triangles
WIDTH = 9 # as above
SPACING_X = 1/math.cos(60*math.pi/180) # trigonomic functions for hypotenuse; conversion of 60 degrees to radiant
SPACING_Y = 1
CANVAS_WIDTH = WIDTH*TRI_HEIGHT/math.sqrt(3)+(WIDTH-1)*SPACING_X + TRI_WIDTH # the width of all half trangles, as there are stuck next to each other, so that only half of it adds to the width PLUS the number of triangles divided by cosine of 60° which represents the spacing between two PLUS one tile to get some distance
CANVAS_HEIGHT = HEIGHT*TRI_HEIGHT+(HEIGHT-1)*1  + TRI_HEIGHT# the height of all triangles PLUS the spacing between all of them apart from the last PLUS one triangle to get some more space
ORIENTATION = True # initialize variable, that flips the orientation of the triangles per triangle
ORIENTATION_START = True # toggle orientation per line
triangles = [] # list to store the Polygons

colors = [  "#ec1b47", # cvjm-rot would normally be e40038, but in the styleguide it is printed as this, so this code uses those colors, the document contains
            "#9c042a",
            "#d61640",
            "#ed4156",
            "#f17887",
            "#ef5b65",
            "#c31239"
          ]


def get_color():
    col = choices(colors, weights=[1 for i in range(len(colors))]) # everything weighed the same - adjust if one color should appear more often
    return col # to-do: return the opacity for translucent tiles


def build_triangle(x:float, y:float, upfacing:bool): # coordinates of the point the most right
    if randint(1,10) == 1:
        return svg.Polygon() # leave some spaces blank by coincidence
    if upfacing:
        col = get_color()
        tri = svg.Polygon(points=[x-0.5*TRI_WIDTH,y, x-TRI_WIDTH,y+TRI_HEIGHT, x,y+TRI_HEIGHT], stroke=col, fill=col)
    else:
        col = get_color()
        tri = svg.Polygon(points=[x,y, x-TRI_WIDTH,y, x-0.5*TRI_WIDTH,y+TRI_HEIGHT], stroke=col, fill=col)
    return tri



for i in range(HEIGHT): # lines
    x = CANVAS_WIDTH + 0.5 * TRI_WIDTH # put on the right side of the canvas and shift it half a triangle beyond, so that the triangle is not fully visible
    y = CANVAS_HEIGHT-TRI_HEIGHT-i*(TRI_HEIGHT+2.5*SPACING_Y) # align at the bottom and then lift it up with every iteration. BTW: don't ask why 2.5 - just a magic number that worked surprisingly fine while trial-and-erroring
    cols = WIDTH-i*HEIGHT+randint(0,i) # draw less tiles in higher rows
    ORIENTATION = ORIENTATION_START
    if cols<=0: # at least one tile in the highest cell
        cols = 1
    for j in range(cols): # columns
       triangles.append(build_triangle(x, y if ORIENTATION else y-0.5*SPACING_Y, ORIENTATION))
       ORIENTATION = not ORIENTATION
       x-= 0.5*TRI_WIDTH+SPACING_X
    ORIENTATION_START = not ORIENTATION_START


canvas = svg.SVG(
        width=CANVAS_WIDTH,
        height=CANVAS_HEIGHT,
        elements=triangles
    )


if __name__ == '__main__':
    print(canvas) # for debugging purposes

    with open("dreieckraster.svg", "w") as file:
        file.write(str(canvas))