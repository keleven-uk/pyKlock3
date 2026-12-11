###############################################################################################################
#    jobStore.py   Copyright (C) <2026>  <Kevin Scott>                                                        #
#                                                                                                             #
#    For changes see history.txt                                                                              #
#                                                                                                             #
#    A store class for the saving and manipulation of jobe.                                                   #
#                                                                                                             #
#    A job is a named object that consists name and path to a job.py.                                         #
#                                                                                                             #
#    import src.classes.jobsStore as aj                                                                       #
#                                                                                                             #
#    jobsStore     = es.jobsStore()                                                                           #
#                                                                                                             #
#    eventsStore.getHeaders           Retrieves the headers for display, as strings.                          #
#    eventsStore.getInterval        Retrieves the intervals for display, as strings.                          #
#    eventsStore.addJob(key, item)  Adds an event to the store.  Key = name, item = all data.                 #
#    eventsStore.getJob(rowKey)     Retrieves an event matching name.                                         #
#    eventsStore.getjobs()          Returns all events as a sorted list.                                      #
#    eventsStore.saveJobs()        Saves the event store to disc in CSV format.                               #
#                                                                                                             #
#    The class should load the CSV file on start up, if not an empty sore is created.                         #
#                                                                                                             #
###############################################################################################################
#                                                                                                             #
#    This program is free software: you can redistribute it and/or modify it under the terms of the           #
#    GNU General Public License as published by the Free Software Foundation, either Version 3 of the         #
#    License, or (at your option) any later Version.                                                          #
#                                                                                                             #
#    This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without        #
#    even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the               #
#    GNU General Public License for more details.                                                             #
#                                                                                                             #
#    You should have received a copy of the GNU General Public License along with this program.               #
#    If not, see <http://www.gnu.org/licenses/>.                                                              #
#                                                                                                             #
###############################################################################################################

import csv

import src.projectPaths as pp


class jobsStore():
    """  A class that implements a store for jobs.
         The store is implemented as a dictionary - [key, item].
         The key is a string - Job Name.
         The item is a list  - Name, Time Period, job.
    """
# ------------------------------------------------------------------------------------- __init__ ----------------------
    def __init__(self, parent, myLogger, myConfig):
        self.parent     = parent
        self.myConfig   = myConfig
        self.myLogger   = myLogger
        self.store      = {}         #  Create the store, an empty dictionary.
        self.Headers    = ["Job Name", "Time Interval", "Frequency", "Job"]
        self.Interval   = ["Hourly"]
        self.storeName  = pp.JB_DATA_PATH

        self.loadJobs()

# ------------------------------------------------------------------------------------- getHeaders --------------------
    @property
    def getHeaders(self):
        """  Returns a list of accepted job Headers i.e. Job Name, Time Interval, Frequency, Job etc.
        """
        return self.Headers
# ------------------------------------------------------------------------------------- getInterval -------------------
    @property
    def getInterval(self):
        """  Returns a list of accepted job Interval i.e. Hourly etc.
        """
        return self.Interval
# ------------------------------------------------------------------------------------- getEvents ---------------------
    def getJobs(self):
        """  Retrieves jobs in list format.
        """
        lstJobs = []
        for key in sorted(self.store):
            lstJobs.append(self.store[key]) 

        return lstJobs
# ------------------------------------------------------------------------------------- saveEvents --------------------
    def saveJobs(self):
        """  Saves the jobs store to a text file in csv format.
        """
        with open (self.storeName, "w", newline="", encoding="utf-8") as csvFile:
            writer = csv.writer(csvFile, quoting=csv.QUOTE_ALL)
            for key in sorted(self.store):
                print(self.store[key])
                writer.writerow(self.store[key])
# ------------------------------------------------------------------------------------- loadEvents --------------------
    def loadJobs(self):
        """  Loads the jobs store from a text file in csv format.
        """
        print(self.storeName)
        try:
            with open (self.storeName, "r", encoding="utf-8") as csvFile:
                csvFile = csv.reader(csvFile)
                for rows in csvFile:
                    key = f"{rows[0]}"
                    item = rows
                    self.store[key] = item

        except FileNotFoundError:
            print(" File not found, will use an empty Jobs store.")
            self.myLogger.info(" File not found, will use an empty Jobs store.")







