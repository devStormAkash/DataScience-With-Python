import matplotlib.pyplot as plt
# 1. Timeline List
years = [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]

# 2. MS Dhoni yearly runs (Note: Played for RPSG during CSK's 2016-2017 suspension)
ms_dhoni_runs = [414, 332, 287, 392, 358, 461, 371, 372, 284, 290, 455, 416, 200, 114, 232, 104, 161, 196, 0]

# 3. Rohit Sharma yearly runs (Note: Played for Deccan Chargers 2008-2010, Mumbai Indians 2011-2026)
rohit_sharma_runs = [404, 362, 404, 372, 433, 538, 390, 482, 489, 333, 286, 405, 332, 381, 268, 332, 417, 418, 283]

# 4. Virat Kohli yearly runs (Note: Played exclusively for Royal Challengers Bengaluru)
virat_kohli_runs = [165, 246, 307, 557, 364, 634, 359, 505, 973, 308, 530, 464, 466, 405, 341, 639, 741, 657, 675]

plt.plot(years,ms_dhoni_runs,color = "green",linestyle=":",label="MSD")
plt.plot(years,rohit_sharma_runs,color = "blue",linestyle="-.",linewidth=2,label="Rohit")
plt.plot(years,virat_kohli_runs,color="red",linestyle="-",linewidth=3,label="King")
plt.legend()
plt.xlabel("Years(IPL SEASON)")
plt.ylabel("Run Scored")
plt.title("Runs MSD vs Rohit vs Virat")
plt.grid()
plt.show()