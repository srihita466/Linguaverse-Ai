from deep_translator import GoogleTranslator

print(
    GoogleTranslator(
        source="en",
        target="hi"
    ).translate("Hello")
)