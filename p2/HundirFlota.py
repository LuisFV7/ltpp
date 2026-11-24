
import random

boardSize = 10
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
mapLetters = {letter: index for index, letter in enumerate(letters)}
fleet = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


def createBoard(value="-"):
    return [[value for _ in range(boardSize)] for _ in range(boardSize)]


def coordToPos(coord):
    coord = coord.strip().upper()

    if len(coord) < 2 or coord[0] not in mapLetters:
        return None

    try:
        row = int(coord[1:]) - 1
    except ValueError:
        return None

    col = mapLetters[coord[0]]

    if row < 0 or row >= boardSize:
        return None

    return row, col


def posToCoord(row, col):
    return letters[col] + str(row + 1)


def printBoard(board, title):
    print("\n" + title)
    print("    " + " ".join(letters))

    for rowIndex in range(boardSize):
        rowText = " ".join(board[rowIndex])
        print(f"{rowIndex + 1:2}: {rowText}")


def getShipCells(row, col, size, vertical):
    cells = []

    for offset in range(size):
        if vertical:
            currentRow = row + offset
            currentCol = col
        else:
            currentRow = row
            currentCol = col + offset

        if currentRow >= boardSize or currentCol >= boardSize:
            return None

        cells.append((currentRow, currentCol))

    return cells


def canPlaceShip(board, cells):
    for row, col in cells:
        for neighborRow in range(max(0, row - 1), min(boardSize, row + 2)):
            for neighborCol in range(max(0, col - 1), min(boardSize, col + 2)):
                if board[neighborRow][neighborCol] != "-":
                    return False

    return True


def placeShip(board, shipMap, shipId, size):
    while True:
        vertical = random.randint(0, 1) == 1

        if vertical:
            row = random.randint(0, boardSize - size)
            col = random.randint(0, boardSize - 1)
        else:
            row = random.randint(0, boardSize - 1)
            col = random.randint(0, boardSize - size)

        cells = getShipCells(row, col, size, vertical)

        if cells is not None and canPlaceShip(board, cells):
            for cellRow, cellCol in cells:
                board[cellRow][cellCol] = "O"
                shipMap[(cellRow, cellCol)] = shipId

            return cells


def placeFleet(board):
    shipMap = {}
    ships = {}

    for shipId, size in enumerate(fleet, start=1):
        cells = placeShip(board, shipMap, shipId, size)
        ships[shipId] = {
            "cells": cells,
            "hits": set()
        }

    return shipMap, ships


def getUserShot(shots):
    while True:
        coord = input("\nIntroduce tu jugada (ej. A5): ")
        position = coordToPos(coord)

        if position is None:
            print("Coordenada incorrecta. Usa una letra A-J y una fila 1-10")
        elif position in shots:
            print("Ya has disparado en esa posición. Prueba otra")
        else:
            shots.add(position)
            return position


def shootAtBoard(board, shipMap, ships, position):
    row, col = position

    if board[row][col] == "-":
        board[row][col] = "+"
        return "water"

    shipId = shipMap[(row, col)]
    board[row][col] = "X"
    ships[shipId]["hits"].add(position)

    if len(ships[shipId]["hits"]) == len(ships[shipId]["cells"]):
        return "sunk"

    return "hit"


def removeImpossibleCells(pending, cells):
    impossible = set()

    for row, col in cells:
        for neighborRow in range(max(0, row - 1), min(boardSize, row + 2)):
            for neighborCol in range(max(0, col - 1), min(boardSize, col + 2)):
                impossible.add((neighborRow, neighborCol))

    for position in impossible:
        if position in pending:
            pending.remove(position)


def getAIShot(pending, targets):
    availableTargets = [position for position in targets if position in pending]

    if availableTargets:
        position = random.choice(availableTargets)
        pending.remove(position)
    else:
        index = random.randint(0, len(pending) - 1)
        position = pending.pop(index)

    return position


def getAINeighbors(position, pending):
    row, col = position
    neighbors = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    return [cell for cell in neighbors if cell in pending]


def readAIResult():
    while True:
        result = input(
            "¿Cómo ha resultado mi disparo "
            "(A: agua, T: tocado, H: hundido)? "
        ).strip().upper()

        if result in ("A", "T", "H"):
            return result

        print("Respuesta incorrecta. Introduce A, T o H")


def main():
    print("¡Bienvenido a Hundir la Flota!")
    print("Voy a distribuir mis barcos...")

    computerBoard = createBoard()
    playerBoard = createBoard()
    playerShotsBoard = createBoard()
    computerShotsBoard = createBoard()

    computerShipMap, computerShips = placeFleet(computerBoard)
    placeFleet(playerBoard)

    print("Flota colocada correctamente")

    playerShots = set()
    pending = [
        (row, col)
        for row in range(boardSize)
        for col in range(boardSize)
    ]

    aiTargets = []
    aiHitChain = []

    playerRemaining = sum(fleet)
    computerRemaining = sum(fleet)

    print("Ya está. Podemos empezar")

    printBoard(playerBoard, "Tu tablero (O = barco)")
    printBoard(computerBoard, "Tablero del ordenador (visible para la práctica)")

    while playerRemaining > 0 and computerRemaining > 0:
        
        printBoard(playerBoard, "Tu tablero (O = barco)")        
        printBoard(playerShotsBoard, "Tus disparos (+ = agua, X = tocado)")
        printBoard(computerBoard, "Tablero del ordenador (visible para la práctica)")
        printBoard(computerShotsBoard, "Disparos del ordenador (+ = agua, X = tocado)")

        position = getUserShot(playerShots)
        result = shootAtBoard(
            computerBoard,
            computerShipMap,
            computerShips,
            position
        )

        row, col = position

        if result == "water":
            playerShotsBoard[row][col] = "+"
            print("Agua. Has fallado")

        elif result == "hit":
            playerShotsBoard[row][col] = "X"
            computerRemaining -= 1
            print("¡Tocado!")

        else:
            playerShotsBoard[row][col] = "X"
            computerRemaining -= 1
            print("¡Hundido!")

        if computerRemaining == 0:
            break

        aiPosition = getAIShot(pending, aiTargets)
        aiRow, aiCol = aiPosition

        print("\nAhora tiro yo:", posToCoord(aiRow, aiCol))

        aiResult = readAIResult()

        if aiResult == "A":
            computerShotsBoard[aiRow][aiCol] = "+"
            print("El ordenador ha fallado")

        elif aiResult == "T":
            computerShotsBoard[aiRow][aiCol] = "X"
            print("El ordenador ha tocado un barco")

            aiHitChain.append(aiPosition)
            playerRemaining -= 1

            aiTargets = []

            for hitPosition in aiHitChain:
                neighbors = getAINeighbors(hitPosition, pending)

                for neighbor in neighbors:
                    if neighbor not in aiTargets:
                        aiTargets.append(neighbor)

        else:
            computerShotsBoard[aiRow][aiCol] = "X"
            print("El ordenador ha hundido un barco")

            sunkCells = aiHitChain + [aiPosition]
            playerRemaining -= 1

            removeImpossibleCells(pending, sunkCells)

            aiTargets = []
            aiHitChain = []

    if computerRemaining == 0:
        print("\n¡Enhorabuena! Has hundido la flota del ordenador")
    else:
        print("\nEl ordenador ha ganado")


if __name__ == "__main__":
    main()