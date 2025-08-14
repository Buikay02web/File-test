from collections import defaultdict
import csv
# read the csv file.
with open ("NigeriaCSV.csv", "r") as file:
    reader = csv.DictReader(file)
    content = [row for row in reader]
    print(content)
# display states by user specified geopolitical region 
    Geopolitical_Region = input("enter a geo region: ").strip()
    print(f"user entered region: {Geopolitical_Region}")
    region_nigeria = [row for row  in content if row ['Geopolitical Region'].strip().lower() == Geopolitical_Region.lower()]
    if not region_nigeria:
        print(f"no state found for region: {Geopolitical_Region}")
    else:
        print(f"states in region {Geopolitical_Region}:")
        for State in region_nigeria:
            print (State['State'])   
#write states to region.csv file
    fieldnames=["State","Capital","Population (2023 estimate)","Geopolitical Region"]
    with open("region.csv", "w",newline="") as file:
        writer = csv.DictWriter(file,fieldnames= fieldnames, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(region_nigeria)       
    print (f"states in {Geopolitical_Region} written to 'region.csv'.")    
# calculate and print total population of each region    
    region_polulation = defaultdict(int)
    for row in content:
        region_polulation[row['Geopolitical Region']] += int (row['Population (2023 estimate)'])
    for reg, pop in region_polulation.items():
        print(f"Total population of {reg}: {pop}")    
#display most populous region
    most_populated_region =max(region_polulation, key=region_polulation.get)
    print(f"Most populated region = {most_populated_region} ({region_polulation[most_populated_region]} people)")
#display states with population less than one million and write to region_population.csv
    low_population_nigeria =[row for row in content if int(row['Population (2023 estimate)']) < 1000000]
    with open ("region_population.csv","w", newline="") as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(low_population_nigeria)
        print("states with population less than one million are written to 'region_population.csv'.")    
