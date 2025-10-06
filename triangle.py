def NumSpaces(lineNumber):
        return (lineNumber - 1)

def NumDrawChars(lineNumber, triangleHeight):
        return (1 + 2 * (triangleHeight - lineNumber))

def PrintNumChars(numCharsToDraw, drawingChar):
        for char in range(numCharsToDraw):
            print(drawingChar, end="")

def DrawTriangleLine(lineNumber, height, drawingCharacter):
        numSpaces = NumSpaces(lineNumber)
        numChars = NumDrawChars(lineNumber, height)
        PrintNumChars(numSpaces, " ")
        PrintNumChars(numChars, drawingCharacter)

def DrawTriangle(height, drawingCharacter):
    lineNumber = 1
    while lineNumber <= height:
        DrawTriangleLine( lineNumber, height, drawingCharacter )
        print()
        lineNumber = (lineNumber + 1)

def AskInput():
    print("This program can draw triangles using any character.")
    height = int(input("What is the height? "))
    drawingCharacter = input("What character should the triangle be drawn with? ")
    DrawTriangle(height, drawingCharacter)

if __name__ == "__main__":
      AskInput()