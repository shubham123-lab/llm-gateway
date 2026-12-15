from app.llm.providers.fake import FakeProvider

def test_fake_provider():
    provider = FakeProvider()
    response=provider.generate("refund kab milega")

    assert response.text == "Fake jawab: refund kab milega"
    assert response.input_tokens == 3
    assert response.output_tokens == 5
    assert response.model == 'fake-model'