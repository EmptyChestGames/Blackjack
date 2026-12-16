import random



BOT_CATEGORIES = {
    # --- The Original Squad & Lore ---
   "Originals": ["Amber", "Tom", "Rose", "Diamond", "Nega Dom", "Regular Guy", "Jax", "Elena", "Vance", 
    "Soren", "Kira", "Milo", "Nadia", "Gideon", "Lyra", "Finn", "Isla", "Ronan", "Selene", "Dax", "Liora",
    "Cyrus", "Eira", "Jasper", "Kael", "Luna", "Orin", "Rhea", "Talon", "Vera", "Zane"],

    # --- Domino: Resonant Star --- 
    "Resonant Stars": ["Domino", "Amber Dawn", "Tom(Tenebris)", "Rose Hawkthorn", "Diamond Dawn", "Nega Dom", "Regular Guy",
    "Priamus", "Scientia", "Tempus", "Fors", "Joe", "Damien", "Starry", "Nega Rose", "Cory"],
    
    # --- Video Game Icons ---
    "Video Game Icons": ["Captain Price", "Master Chief", "Lara Croft", "Geralt of Rivia", "Kratos", "Aloy", "Ellie", "Joel", 
    "Nathan Drake", "Samus Aran", "Link", "Mario", "Luigi", "Sonic the Hedgehog", "Pikachu", "Kirby", "Donkey Kong"],
    
    # --- Bikini Bottom Crew ---
    "Bikini Bottom Crew": ["Spongebob Squarepants", "Patrick Star", "Squidward Tentacles", "Mr. Krabs", "Plankton", "Sandy Cheeks", 
    "Gary the Snail", "Karen Plankton", "Larry the Lobster", "Pearl Krabs", "Mrs. Puff", "Bubble Bass", "Flying Dutchman"],
    
    # --- Classic Cartoons & Mystery Inc. ---
    "Mystery Inc": ["Scooby-Doo", "Shaggy Rogers", "Velma Dinkley", "Daphne Blake", "Fred Jones", "Scrappy-Doo"],

    "Classic Cartoons": ["Marvin the Martian", "Bugs Bunny", "Daffy Duck", "Porky Pig", "Elmer Fudd", "Tweety Bird", "Sylvester the Cat", "Yosemite Sam", "Foghorn Leghorn"],

    
    # --- Rick and Morty ---
    "Rick And Morty": ["Rick Sanchez", "Morty Smith", "Summer Smith", "Beth Smith", "Jerry Smith", "Birdperson", "Squanchy", 
    "Mr. Meeseeks", "Mr. Poopybutthole", "Tammy Guetermann", "Abradolf Lincler", "Krombopulos Michael", "Unity", "Evil Morty"], 
    
    # --- Scott Pilgrim ---
    "Scott Pilgrim": [ "Scott Pilgrim", "Ramona Flowers", "Knives Chau", "Stephen Stills", "Gideon Graves", "Envy Adams", 
    "Wallace Wells", "Todd Ingram", "Roxy Richter", "Lucas Lee", "Matthew Patel", "The Katayanagi Twins"], 
    
    # --- US Presidents ---
    "US Presidents": ["George Washington", "Abraham Lincoln", "Thomas Jefferson", "Benjamin Franklin", "Alexander Hamilton", 
    "John Adams", "James Madison", "James Monroe", "Andrew Jackson", "Martin Van Buren", "William Henry Harrison", "John Tyler", "James K. Polk", "Zachary Taylor", "Millard Fillmore"],
    
    # --- Supernatural ---
    "Supernatural": ["Sam Winchester", "Dean Winchester", "Castiel", "Crowley", "Bobby Singer", "Lucifer Morningstar", 
    "Rowena MacLeod", "Jack Kline", "Charlie Bradbury", "Kevin Tran", "Gabriel", "Metatron", "Amara", "Abaddon"],
    
    # --- Marvel Multiverse & Rivals Roster ---
    "Marvel Universe": ["Luna Snow", "Emma Frost", "Bucky Barnes", "Thor", "Tony Stark", "Steve Rogers", "Natasha Romanoff", 
    "Bruce Banner", "Clint Barton", "Wanda Maximoff", "Vision", "Peter Parker", "Stephen Strange", "T'Challa", 
    "Carol Danvers", "Scott Lang", "Sam Wilson", "Nick Fury", "Loki", "Thanos", "Jeff the Land Shark", "Magik", "Galacta"],

    # --- Culinary Legends & Fast-Food Royalty ---
    "Food" : ["Gordon Ramsay", "Guy Fieri", "Bobby Flay", "Julia Child", "Chef Boyardee", 
    "Ronald McDonald", "The Burger King", "Wendy", "Colonel Sanders", "Grimace", 
    "The Noid", "Swedish Chef", "Remy the Rat", "Sanji", "Salt Bae"],

    # --- Breaking Bad ---
    "Breaking Bad": ["Walter White", "Jesse Pinkman", "Saul Goodman", 
    "Gustavo Fring", "Hank Schrader", "Mike Ehrmantraut", "Tuco Salamanca", 
    "Badger", "Skinny Pete", "Lalo Salamanca"],

    # --- GTA --- 
    "GTA": ["CJ", "Trevor Philips", "Michael De Santa", "Franklin Clinton", 
    "Lester Crest", "Tommy Vercetti", "Niko Bellic", "Big Smoke", 
    "Lamont Davis", "Kent Paul"],

    # --- Anime ---
    "Anime": ["Goku", "Naruto Uzumaki", "Monkey D. Luffy", "Saitama", 
    "Light Yagami", "Levi Ackerman", "Roronoa Zoro", "Kakashi Hatake", 
    "Satoru Gojo", "Eren Yeager"],

    "MGS": ["Solid Snake", "Big Boss", "Revengeance Raiden", "Revolver Ocelot", 
    "Kazuhira Miller", "Quiet", "Psycho Mantis", "Sniper Wolf", 
    "Liquid Snake", "Solidus Snake"]
}

''' Easy Full List Repaste: "Originals", "Anime", "Resonant Stars", "Video Game Icons", "Bikini Bottom Crew",
                      "Mystery Inc", "Classic Cartoons", "Rick And Morty", "Scott Pilgrim", "US Presidents",
                      "Supernatural", "Marvel Universe", "Food", "Breaking Bad", "GTA", "MGS"
'''
allowed_categories = ["Originals", "Anime", "Resonant Stars", "Video Game Icons", "Bikini Bottom Crew",
                      "Mystery Inc", "Classic Cartoons", "Rick And Morty", "Scott Pilgrim", "US Presidents",
                      "Supernatural", "Marvel Universe", "Food", "Breaking Bad", "GTA", "MGS"]

BOT_NAMES = []

def resetBotNames():
    global BOT_NAMES
    BOT_NAMES.clear()
    for category in allowed_categories:
        BOT_NAMES += BOT_CATEGORIES[category]



def drawBotName():
    random.shuffle(BOT_NAMES)
    return BOT_NAMES.pop(random.randint(0, len(BOT_NAMES) - 1))