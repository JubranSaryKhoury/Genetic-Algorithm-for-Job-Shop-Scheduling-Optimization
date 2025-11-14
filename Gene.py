class Gene:
    def __init__(self, JobNumber, Order, Machine, Time):
        self.JobNumber = JobNumber
        self.Order = Order
        self.Machine = Machine
        self.Time = Time
    def __getitem__(self,key):
        if key==0:
            return self.JobNumber
        if key==1:
            return self.Order
        if key==2:
            return self.Machine
        if key==3:
            return self.Time
