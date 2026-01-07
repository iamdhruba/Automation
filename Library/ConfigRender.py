import configparser

def configRead(section,key):
    config = configparser.ConfigParser()
    config.read("Configuration/Config.cfg")
    return config.get(section, key)


# print(configRead('Details', 'API_URL'))


def elementsRead(section,key):
    config = configparser.ConfigParser()
    config.read("Configuration/Elements.cfg")
    return config.get(section, key)
