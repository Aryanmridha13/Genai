import re 
class TextNomalization:
    def __init__(self,data):
        if type(data) == str:
            self.data == data
        else:
            print("invalid data type")
            exit()
    def remove_thml_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
    def remove_urls(self)->str:
        self.data=re.findall(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}',self.data)
    def lower_case(self)->str:
        self.data = self.data.lower().strip()

    def expand_constraction(self)-> str:
        import contractions
        self.data = contractions.fix(self.data)
    
def handling_emojis(self) -> str:
    import emoji
    try:
        option = int(input(
            '''Select option
            Replace emoji - Option 1
            Text Emoji - Option 2
            '''
        ))

        if option == 1:
            self.data = emoji.replace_emoji(self.data, '')

        elif option == 2:
            self.data = emoji.demojize(self.data)

        else:
            raise ValueError("invalid option")

        return self.data

    except Exception as e:
        print(f"error is: {e}")
        # return self.data

    def correct_spelling(self)-> str:
         from textblob import TextBlob
         self.data = str(TextBlob(self.data).correct())

    def remove_duplicate_content(self)->str:
        data = []
        contents = self.data.split('.') 
        for sentence in self.data.split('\n\n'):
            if sentence not in data:
                data.append(sentence)
        self.data =  ' '.join(data)        


    def remove_punctuation(self) -> str:
        import string
        punc = string.punctuation
        re.sub(f'[{punc}]','',self.data)

    def remove_whitespace(self)->str:
        self.data = re.sub(r'\s+',' ',self.data)
    # def tokenize(self)->str:


            
