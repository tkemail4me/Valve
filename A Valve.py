""" Valve.py -- Discussion re Class inheritance for

A simple on/off valve - this simply turns on and off the liquid or gas flow at 100% of the possible flow.

Use this as basis to create a Modulating valve class.

TPRG2131 Fall 202x Test 1 Oct 


"""
class Valve(object):
    """Model a fixed valve."""
    def __init__(self, rate):
        """Constructor sets the standard valve flow in litres."""
        self.flow_rate = rate

    def Max_flow(self, bore):
        """Given a bore, return the flow."""        
        #return bore / self.flow_rate
        return self.flow_rate

    def __str__(self):
        """Return a string representation of the flow_rate."""
        return "Ltrs=" + str(self.flow_rate)

    def Status(self, state):
        """ Set the current valve state on/off [True/False]"""
        if state == True:
            self.state = True
        else:
            self.state = False
            self.flow_rate = 0
        return self.state

class ModValve(Valve):
    def __init__(self, val1, val2):
        self.val2 = val2
        
        

if __name__ == "__main__":
    while True: 
        Valve_state = input("Enter state of the state ? ")
        if Valve_state == "True":
            Valve_state = True
        else:
            Valve_state = False
        print("A standard On/Off valve :-")
        valve1 = Valve(5.0)
        valve1.Status(Valve_state)
        print("Valve 1: volume = ", val1)
        print("Valve1: Open =", valve1.state, " - Has a Bore size of 10.0mm, Flow rate = ", valve1.Max_flow(100.0))
        print ()
    
    ## UNCOMMENT THIS BLOCK TO TEST ModValve
    print("A modulating valve :-")
     val2 = ModValve(25.0)
     print("Valve 2: volume =", val2)
     print("Valve 2 100% open: bore=10.0"," Actual Rate = ",val2.actual_rate )
     val2.set_rate(50.0)
     print("Valve 2 50% open: bore=10.0,", " Actual Rate = ",val2.actual_rate)
     val2.set_rate(30.0)
     print("Valve 2 30% open: bore=10.0,", " Actual Rate = ",val2.actual_rate)