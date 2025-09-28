from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import os
from pymongo import MongoClient
from dotenv import load_dotenv
import time

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)
db = client["scraping_db"]
collection = db["fixtures"]

collection.delete_many({})   

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.icc-cricket.com/fixtures-results")

time.sleep(25) 

html = driver.page_source

soup = BeautifulSoup(html, "html.parser")


cards = soup.find_all("div", class_="si-tab-card-section")
print(len(cards))


for card in cards:
    date = card.find("h3", class_="si-title").get_text(strip=True)
    matchDay = card.find("div",class_="si-card-list")
    matches = matchDay.find_all("div",class_="si-card-item")
    for match in matches:
        format = match.find("span", class_="si-card-format")
        if format:
            format=format.get_text()
        status = match.find("span", class_="si-card-status")
        if status:
            status=status.get_text()
        info = match.find("span", class_="si-card-match-info")
        if not info:
            info = match.find("span", class_="si-card-info")
        if info:
            info=info.get_text(strip=True)
        venue = match.find("span",class_="si-card-venue")
        if venue:
            venue=venue.get_text()
        teams = match.find_all("span",class_="si-fname si-name")
        result = match.find("span",class_="si-card-result").get_text()
        data = {
            "date":date,
            "format":format,
            "status":status,
            "info":info,
            "venue":venue,
            "result":result
        }
       
        teams_list = [team.get_text(strip=True) for team in teams]
        data.update({"teams":teams_list})
        filter_query = {
            "date": date,
            "teams": teams_list
        }
        collection.update_one(filter_query, {"$set": data}, upsert=True)

collection = db["team_rankings_mens"]
collection.delete_many({})

driver.get("https://www.icc-cricket.com/index")
time.sleep(15)

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

tables = soup.find_all("span",class_="si-country")
collection.insert_one({
    "title": "TEST - TEAM RANKINGS",
    "texts": [tables[i].get_text(strip=True) for i in range(0,5)]
})
collection.insert_one({
    "title": "ODI - TEAM RANKINGS",
    "texts": [tables[i].get_text(strip=True) for i in range(5,10)]
})
collection.insert_one({
    "title": "T20 - TEAM RANKINGS",
    "texts": [tables[i].get_text(strip=True) for i in range(10,15)]
})

collection = db["team_rankings_womens"]
collection.delete_many({})

collection.insert_one({
    "title": "ODI - TEAM RANKINGS",
    "texts": [tables[i].get_text(strip=True) for i in range(15,20)]
})
collection.insert_one({
    "title": "T20 - TEAM RANKINGS",
    "texts": [tables[i].get_text(strip=True) for i in range(20,25)]
})

driver.get("https://www.icc-cricket.com/rankings/mens-player-rankings")
time.sleep(15)

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

playersFirstName = soup.find_all("span",class_="si-name si-fname")
playersLastNames = soup.find_all("span",class_="si-name si-lname")
players = []
for i in range(0,45):
    players.append(playersFirstName[i].get_text()+" "+playersLastNames[i].get_text())
    print(i,players[i])

collection = db["player_batting_rankings_mens"]
collection.delete_many({})

collection.insert_one({
    "title": "TEST - BATTING RANKINGS",
    "texts": [players[i] for i in range(0,5)]
})
collection.insert_one({
    "title": "ODI - BATTING RANKINGS",
    "texts": [players[i] for i in range(5,10)]
})
collection.insert_one({
    "title": "T20 - BATTING RANKINGS",
    "texts": [players[i] for i in range(10,15)]
})


collection = db["player_bowling_rankings_mens"]
collection.delete_many({})

collection.insert_one({
    "title": "TEST - BOWLING RANKINGS",
    "texts": [players[i] for i in range(15,20)]
})
collection.insert_one({
    "title": "ODI - BOWLING RANKINGS",
    "texts": [players[i] for i in range(20,25)]
})
collection.insert_one({
    "title": "T20 - BOWLING RANKINGS",
    "texts": [players[i] for i in range(25,30)]
})



collection = db["player_allrounder_rankings_mens"]
collection.delete_many({})

collection.insert_one({
    "title": "TEST - ALLROUNDER RANKINGS",
    "texts": [players[i] for i in range(30,35)]
})
collection.insert_one({
    "title": "ODI - ALLROUNDER RANKINGS",
    "texts": [players[i] for i in range(35,40)]
})
collection.insert_one({
    "title": "T20 - ALLROUNDER RANKINGS",
    "texts": [players[i] for i in range(40,45)]
})


driver.get("https://www.icc-cricket.com/rankings/womens-player-rankings")
time.sleep(15)

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

playersFirstName = soup.find_all("span",class_="si-name si-fname")
playersLastNames = soup.find_all("span",class_="si-name si-lname")
players = []
for i in range(0,30):
    players.append(playersFirstName[i].get_text()+" "+playersLastNames[i].get_text())
    print(i,players[i])

collection = db["player_batting_rankings_womens"]
collection.delete_many({})

collection.insert_one({
    "title": "ODI - BATTING RANKINGS",
    "texts": [players[i] for i in range(0,5)]
})
collection.insert_one({
    "title": "T20 - BATTING RANKINGS",
    "texts": [players[i] for i in range(5,10)]
})


collection = db["player_bowling_rankings_womens"]
collection.delete_many({})

collection.insert_one({
    "title": "ODI - BOWLING RANKINGS",
    "texts": [players[i] for i in range(10,15)]
})
collection.insert_one({
    "title": "T20 - BOWLING RANKINGS",
    "texts": [players[i] for i in range(15,20)]
})

collection = db["player_allrounder_rankings_womens"]
collection.delete_many({})

collection.insert_one({
    "title": "ODI - ALLROUNDER RANKINGS",
    "texts": [players[i] for i in range(20,25)]
})
collection.insert_one({
    "title": "T20 - ALLROUNDER RANKINGS",
    "texts": [players[i] for i in range(25,30)]
})



driver.quit()
