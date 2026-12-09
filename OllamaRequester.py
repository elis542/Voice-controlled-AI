import requests

class myOllamaReq:
    def __init__(self, modelName : str, port = 11434, adress = "http://localhost:"):
        self.modelName = modelName
        self.port = port
        self.adress = adress

        self.memory = []
        self.systemprompt = ""

    def setSystemprompt(self, prompt):
        self.systemprompt = prompt

    def requestBuilder(self, content : str) -> list:
        response = []
        response.append({"role" : "system", "content" : self.systemprompt})

        for message in self.memory:
            response.append(message)

        response.append({"role" : "user", "content" : content})

        return response

    def sendRequest(self, content : str) -> str:
        request = self.requestBuilder(content)

        my_request = {"model" : self.modelName, "messages" : request, "stream" : False}

        response = requests.post(f'{self.adress}{self.port}/api/chat', json=my_request)

        if not response.ok:
            print("Dåligt svar av ollama :(")
            return ""
        
        response = response.json()
        response = response["message"]["content"]

        self.memory.append({"role" : "user", "content" : content})
        self.memory.append({"role" : "assistant", "content" : response})

        return response

    def getModel(self):
        return self.modelName


    