## network toolkit main menu, this is the file you run to start the program
## run it in an administrator terminal because the packet sniffer needs admin rights

## this gets the start function for each tool from its own file
## all the tools are in the tools folder so we write tools. before the file name
## from tools.port_scanner means the port_scanner.py file in the tools folder
## and import start_port_scanner is the function inside it
## this keeps Main.py short because each tool lives in its own file
from tools.port_scanner import start_port_scanner
from tools.NetworkSniffer import start_sniffer
from tools.NetworkScanner import start_network_scanner
## the menu is a while loop that keeps showing until the user quits
##.tools means the tools folder, and the file name is the name of the file without .py
## and then start sniffer is defined in that file, so we can call it here to run the sniffer
## its passed through to this main soi we can sue the tools funciton 

## the logo that prints when the program starts
## the r before the quotes stops python reading the backslashes as special characters
logo = r"""
  ╔═══════════════════════════════════════════╗
  ║                                           ║
  ║   _   _ ______ _______          _____     ║
  ║  | \ | |  ____|__   __|        / ____|    ║
  ║  |  \| | |__     | | ___  ___ | |  __     ║
  ║  | . ` |  __|    | |/ _ \/ _ \| | |_ |    ║
  ║  | |\  | |____   | | (_) | (_) | |__| |   ║
  ║  |_| \_|______|  |_|\___/ \___/ \_____|   ║
  ║                                           ║
  ║        N E T W O R K   T O O L K I T      ║
  ║      [o]---[o]---[o]   cli edition   •     ║
  ╚═══════════════════════════════════════════╝
"""
## print the logo once at the start, its outside the loop so it doesnt print every time the menu shows
print(logo)

## while True keeps showing the menu over and over until the user quits
while True:
    ## print the menu options
    ## the \n at the start adds an empty line so the menu doesnt get squashed under the last tool
    print("\n=== Network Toolkit ===")
    print("1. Packet sniffer")
    print("2. Port scanner")
    print("3. Network scanner")
    print("0. Quit")

    ## prompt user to pick a tool
    ## input always gives back text so the cases below use "1" not 1
    choice = input("Choose an option: ")

    ## match is like a switch, it checks the choice against each case
    match choice:
        ## each case runs the start function for that tool
        ## when the tool finishes it comes back here and the loop shows the menu again
        ## 1 runs the packet sniffer from tools/sniffer.py
        case "1":
            start_sniffer()
        ## 2 runs the port scanner from tools/port_scanner.py
        case "2":
            start_port_scanner()
        ## 3 runs the network scanner from tools/Scanner.py
        case "3":
            start_network_scanner()
        ## 0 quits the program
        case "0":
            print("Goodbye!")
            ## break leaves the while loop which ends the program
            break
        ## case _ catches anything that didnt match the cases above
        ## e.g. if the user types 5 or a letter it tells them to try again instead of crashing
        case _:
            print("Not an option, try again.")
