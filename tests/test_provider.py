import pytest
from faker import Faker

from faker_ai import AiProvider


@pytest.fixture
def faker():
    fake = Faker()
    fake.add_provider(AiProvider)
    return fake


class TestBasicMethods:
    def test_ai_model(self, faker):
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        for _ in range(50):
            result = faker.ai_model()
            assert isinstance(result, str)
            assert result in MODEL_CORRELATIONS

    def test_ai_company(self, faker):
        for _ in range(50):
            result = faker.ai_company()
            assert isinstance(result, str)
            assert len(result) > 0

    def test_ai_architecture(self, faker):
        for _ in range(50):
            result = faker.ai_architecture()
            assert isinstance(result, str)
            assert len(result) > 0

    def test_ml_framework(self, faker):
        for _ in range(50):
            result = faker.ml_framework()
            assert isinstance(result, str)
            assert result in AiProvider.ml_frameworks

    def test_ai_task(self, faker):
        for _ in range(50):
            result = faker.ai_task()
            assert isinstance(result, str)
            assert len(result) > 0

    def test_ai_modality(self, faker):
        for _ in range(50):
            result = faker.ai_modality()
            assert isinstance(result, str)
            assert result in ("text", "image", "audio", "video")

    def test_ai_dataset(self, faker):
        for _ in range(50):
            result = faker.ai_dataset()
            assert isinstance(result, str)
            assert result in AiProvider.ai_datasets


class TestCorrelationMethods:
    def test_ai_model_for_company(self, faker):
        model = faker.ai_model_for_company("OpenAI")
        assert faker.ai_company_for_model(model) == "OpenAI"

    def test_ai_model_for_company_invalid(self, faker):
        with pytest.raises(ValueError, match="No models found"):
            faker.ai_model_for_company("NonExistentCompany")

    def test_ai_company_for_model(self, faker):
        company = faker.ai_company_for_model("GPT-5.2")
        assert company == "OpenAI"

    def test_ai_company_for_model_invalid(self, faker):
        with pytest.raises(ValueError, match="not found"):
            faker.ai_company_for_model("NonExistentModel")

    def test_ai_tasks_for_model(self, faker):
        tasks = faker.ai_tasks_for_model("Claude Opus 4.7")
        assert isinstance(tasks, list)
        assert "reasoning" in tasks

    def test_ai_models_for_task(self, faker):
        models = faker.ai_models_for_task("text-generation")
        assert isinstance(models, list)
        assert len(models) > 0

    def test_ai_models_by_architecture(self, faker):
        models = faker.ai_models_by_architecture("Diffusion")
        assert isinstance(models, list)
        assert len(models) > 0

    def test_ai_models_by_modality(self, faker):
        models = faker.ai_models_by_modality("video")
        assert isinstance(models, list)
        assert len(models) > 0

    def test_ai_parameters_for_model(self, faker):
        params = faker.ai_parameters_for_model("gpt-oss-120b")
        assert params == "120B"

    def test_catalog_includes_recent_models(self, faker):
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        expected_models = {
            "GPT-5.2",
            "GPT-5.2 pro",
            "GPT-5.3-Codex",
            "GPT-5.3-Codex-Spark",
            "Claude Opus 4.7",
            "Gemini 3 Pro Preview",
            "Llama 4 Maverick",
            "Mistral Small 4",
            "Grok 4.20",
            "DeepSeek-V3.2",
            "Cohere Transcribe",
        }
        assert expected_models.issubset(MODEL_CORRELATIONS)

    def test_catalog_includes_july_2026_refresh_models(self, faker):
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        expected_models = {
            "Claude Fable 5",
            "Claude Sonnet 5",
            "Claude Opus 4.8",
            "Claude Haiku 4.5",
            "GPT-5.5",
            "GPT-5.4",
            "GPT Image 2",
            "Gemini 3.5 Flash",
            "Gemini 3.1 Pro Preview",
            "Gemma 4 31B",
            "Gemini Omni Flash Preview",
            "Muse Spark",
            "Mistral Medium 3.5",
            "DeepSeek-V4-Pro",
            "DeepSeek-V4-Flash",
            "Grok 4.3",
            "Grok Imagine Video 1.5",
            "Qwen3.7-Max",
            "Qwen3.5",
            "GLM-5.2",
            "Kimi K2.6",
            "Command A+",
            "FLUX.2 pro",
            "Midjourney v8",
            "Runway Gen-4.5",
            "Kling 3.0",
            "Ideogram 4.0",
            "Stable Audio 3.0",
            "Eleven Music v2",
            "Phi-4-reasoning-vision",
        }
        assert expected_models.issubset(MODEL_CORRELATIONS)

    def test_claude_5_family_correlations(self, faker):
        for model in ("Claude Fable 5", "Claude Sonnet 5", "Claude Haiku 5.5"):
            assert faker.ai_company_for_model(model) == "Anthropic"
            assert faker.ai_parameters_for_model(model) == "undisclosed"
            tasks = faker.ai_tasks_for_model(model)
            assert "reasoning" in tasks
            assert "agentic workflow" in tasks

    def test_new_open_weights_parameter_counts(self, faker):
        assert faker.ai_parameters_for_model("DeepSeek-V4-Pro") == "1.6T total / 49B active"
        assert faker.ai_parameters_for_model("Kimi K2.6") == "1T total / 32B active"
        assert faker.ai_parameters_for_model("Qwen3.5") == "397B total / 17B active"
        assert faker.ai_parameters_for_model("Mistral Medium 3.5") == "128B"
        assert faker.ai_parameters_for_model("Gemma 4 26B") == "26B total / 3.8B active"

    def test_new_vendor_moonshot_ai(self, faker):
        assert faker.ai_company_for_model("Kimi K2.6") == "Moonshot AI"
        assert faker.ai_company_for_model("Kimi K3") == "Moonshot AI"
        assert faker.ai_model_for_company("Moonshot AI") in {"Kimi K2.6", "Kimi K3", "Kimi K3.1 Pro"}

    def test_catalog_keeps_verified_legacy_models(self, faker):
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        expected_models = {
            "GPT-4o",
            "GPT-4",
            "DALL-E 3",
            "Claude Opus 4.6",
            "Claude Sonnet 4.5",
            "Claude 3 Opus",
            "Gemini 1.5 Pro",
            "Gemma 2 27B",
            "Imagen 4",
            "Veo 2",
            "Mixtral 8x22B",
            "DeepSeek-V3",
            "Qwen2.5",
            "Qwen-VL-Max",
            "Command R+",
            "Stable Diffusion XL",
            "Recraft V3",
            "Ideogram 3.0",
            "Phi-3",
            "Falcon 180B",
        }
        assert expected_models.issubset(MODEL_CORRELATIONS)

    def test_catalog_includes_the_september_2026_refresh(self, faker):
        """Pin the models added in the 2026-09 refresh.

        Every name here was checked against the vendor's own model
        documentation, not a third-party timeline: Anthropic's models overview,
        OpenAI's models reference, Google's Gemini API models page, and xAI's
        model docs.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        refreshed_models = {
            # Anthropic — platform.claude.com models overview
            "Claude Opus 5",
            "Claude Fable 5.1",
            "Claude Mythos 5.1",
            # OpenAI — developers.openai.com models reference
            "GPT-6 Astra",
            "GPT-5.6 Sol",
            "GPT-5.6 Luna",
            "GPT-5.6 Terra",
            "GPT Realtime 2.1",
            "GPT Realtime 2.1 Mini",
            # Google DeepMind — ai.google.dev Gemini API models
            "Gemini 3.6 Flash",
            "Gemini 3.7 Flash",
            "Gemini 3.8 Flash",
            "Gemini 3.5 Flash-Lite",
            "Gemini 3.5 Transcribe",
            "Gemini Robotics ER 2",
            # xAI — docs.x.ai models
            "Grok 4.5",
            "Grok 4.6",
            "Grok Imagine Image 2.0",
        }
        assert refreshed_models.issubset(MODEL_CORRELATIONS)

    def test_catalog_includes_the_late_september_2026_refresh(self, faker):
        """Pin the models added in the late-September 2026 refresh.

        Each name appears verbatim on the vendor's own model page, and its
        release was dated from the vendor's changelog or release notes, never
        from a third-party timeline.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        refreshed_models = {
            # Anthropic — platform.claude.com models overview + release notes
            "Claude Opus 5.5",
            "Claude Sonnet 5.5",
            # OpenAI — developers.openai.com models reference + changelog
            "GPT-6 Sol",
            "GPT-6 Luna",
            "GPT-5.6 Cyber",
            "GPT Image 2.5 Sunburst",
            "GPT Image 2.5 Flare",
            "GPT Live 1",
            "GPT Realtime Translate",
            "GPT Realtime Whisper",
            "GPT Realtime 1.5",
            "GPT Transcribe",
            # Google DeepMind — ai.google.dev Gemini API models + changelog
            "Gemini 3.8 Live",
            "Gemini 3.8 Flash TTS",
            "Gemini 3.8 Flash-Lite TTS",
            "Gemini 3.1 Flash-Lite",
            "Gemini 3.1 Flash-Lite Image",
            "Veo 3.1 Lite",
            "Lyria 3.5",
            "Gemini Robotics ER 1.6",
            # xAI — docs.x.ai models + release notes
            "Grok 4.7",
            "Grok Voice Think Fast 2.0",
            # Meta — developer.meta.com / llama.com model pages
            "Muse Spark 1.3",
            # Mistral AI — docs.mistral.ai models overview + changelog
            "OCR 4.1",
            # Zhipu AI — docs.z.ai release notes
            "GLM-5.3",
            # DeepSeek — api-docs.deepseek.com change log
            "DeepSeek-V4.1-Flash",
            # Moonshot AI — platform.kimi.ai docs
            "Kimi K3",
            # ElevenLabs — elevenlabs.io/docs/models + changelog
            "Eleven v4",
            "Eleven v4 Turbo",
            "Scribe v2 Medical",
            # Black Forest Labs — docs.bfl.ai release notes
            "FLUX 3",
            # Alibaba Cloud — Model Studio "newly released models"
            "Qwen3.8-Max",
            "Qwen3.8-2.4T-A95B",
            "Qwen3.8-Flash",
            "Qwen3.8-27B",
            "Qwen3.8-Omni-Flash",
            "Qwen-Image-3.0",
            "Wan3.0",
            # Midjourney — updates.midjourney.com
            "Midjourney v8.1",
            "Midjourney v8.2",
        }
        assert refreshed_models.issubset(MODEL_CORRELATIONS)
        for name in refreshed_models:
            assert MODEL_CORRELATIONS[name]["release_year"] == 2026, name

        # Parameter counts only where the vendor published them.
        assert faker.ai_parameters_for_model("Qwen3.8-2.4T-A95B") == "2.4T total / 95B active"
        assert faker.ai_parameters_for_model("Qwen3.8-27B") == "27B"
        # Moonshot's model list published the count after the release.
        assert faker.ai_parameters_for_model("Kimi K3") == "2.8T total / 104B active"

    def test_catalog_includes_the_october_2026_refresh(self, faker):
        """Pin the models added in the October 2026 refresh.

        Each name appears verbatim on the vendor's own model page, changelog,
        release notes or launch post, which also dates the release. Previews,
        aliases and snapshots of models already listed were left out.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        refreshed_models = {
            # Anthropic — platform.claude.com release notes
            "Claude Haiku 5.5",
            # OpenAI — developers.openai.com changelog + models reference
            "GPT-6.1 Sol",
            "GPT Live Transcribe",
            "GPT-Rosalind",
            # Google DeepMind — Gemini API changelog + Gemma releases
            "Gemini 4 Argon",
            "Gemini Nano Banana 2.1",
            "Gemini Omni Flash",
            "Gemini 3.8 Live Extended Thinking",
            "EmbeddingGemma 2",
            # Meta — research.meta.ai + dev.meta.ai
            "Muse Image",
            "Muse Spark 1.1",
            "Muse Spark 1.2",
            "Muse Glimmer",
            "Muse Voice Transcribe",
            "Muse Spark Open",
            # xAI — docs.x.ai release notes
            "Grok Voice 3.0",
            "Grok Voice Transcribe 2.0",
            # Alibaba Cloud — Model Studio "newly released models"
            "Qwen3.7-Flash",
            "Qwen3.7-Text-Embedding",
            "Qwen-Image-3.0-Pro",
            "Qwen-Image-2.1-Pro",
            "Qwen-Image-2.1-Turbo",
            "Qwen-MT-Image-2.0",
            "Qwen-Audio-3.0-TTS-Plus",
            "Qwen-Audio-3.0-TTS-Flash",
            "Qwen-Audio-3.0-ASR-Flash",
            "Qwen-Audio-3.0-Realtime-Plus",
            "Qwen-Audio-3.0-Realtime-Flash",
            "Qwen-Audio-3.1-Realtime-Plus",
            # Cohere — docs.cohere.com changelog
            "Cohere Embed v5 Pro",
            "Cohere Embed v5 Fast",
            "North Small Translate",
            "Cohere Parse",
            "Cohere Transcribe Arabic",
            # Black Forest Labs — docs.bfl.ai release notes
            "FLUX 3 Image Klein",
            # ByteDance — seed.bytedance.com launch posts
            "Seedream 5.0 Pro",
            "Seedance 2.5",
            "Seed Audio 1.0",
            "SeedRealtime",
            # ElevenLabs — elevenlabs.io/docs changelog + models
            "Eleven Music v2.5",
            # Microsoft — microsoft.ai news
            "MAI-Transcribe-2",
            "MAI-Transcribe-2-Streaming",
            "MAI-Voice-2.1",
            "MAI-Voice-2.1-Flash",
            # Pika Labs — pika.art blog
            "Pika Speech",
            "Pika Music",
            "Pika SFX",
            "Pika Soundtrack",
            # Recraft — recraft.ai blog
            "Recraft V4.1 Flash",
            # Ideogram — developer.ideogram.ai API reference
            "Ideogram 4.5",
            # Zhipu AI — docs.z.ai release notes
            "GLM-5.3-Flash",
            # TII — tii.ae news
            "Falcon-Emirati",
            "Falcon-ASR",
            "Falcon-OCR-Arabic",
            # Cartesia — docs.cartesia.ai changelog
            "Sonic 3.6",
            # Released before July 2026 and missed until now; their siblings
            # (Claude Mythos 5.1, Gemini 3 Pro Image Preview) were listed.
            "Claude Mythos 5",
            "Gemini 3 Pro Image",
        }
        assert refreshed_models.issubset(MODEL_CORRELATIONS)

    def test_catalog_includes_the_december_2026_refresh(self, faker):
        """Pin the models added in the December 2026 refresh.

        Each name appears verbatim on the vendor's own model page, changelog,
        release notes, launch post or model card, which also dates the
        release. Previews, aliases, snapshots and speed variants of models
        already listed were left out.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        refreshed_models = {
            # Anthropic — platform.claude.com release notes
            "Claude Fable 5.2",
            "Claude Mythos 5.2",
            # OpenAI — developers.openai.com changelog
            "GPT-6.1 Terra",
            "GPT-6.2 Astra",
            "GPT-6.2 Sol",
            "GPT-6 Cyber",
            "GPT-6 Rosalind",
            "GPT Image 2.6 Sunburst",
            "GPT Image 2.6 Flare",
            "GPT Live 1.1",
            # Google DeepMind — Gemini API changelog, Gemma releases, model cards
            "Gemini 4 Carbon",
            "Gemini 4 Hydrogen",
            "Gemini 4 Neon",
            "Gemini Decision 1",
            "Gemini 4 Live",
            "Gemini 4 Live Translate",
            "Gemini Omni 1.2 Flash",
            "Genie 4",
            "CellGemma",
            "MedGemma 2 26B",
            "MedGemma 2 4B",
            # Alibaba Cloud — Model Studio "newly released models"
            "Qwen4-Max",
            "Qwen4-35B-A3B",
            "Qwen-Audio-3.1-TTS-Flash",
            "Qwen-Audio-3.1-TTS-Plus",
            "Qwen-Audio-3.1-TTS-Next",
            "Qwen-Audio-3.1-Realtime-Flash",
            "Qwen-Audio-3.1-Live",
            # Zhipu AI — docs.z.ai
            "GLM-5.4",
            # Moonshot AI — platform.kimi.ai docs + model card
            "Kimi K3.1 Pro",
            # Cohere — docs.cohere.com changelog
            "Cohere Rerank 5 Pro",
            "Cohere Rerank 5 Fast",
            # ElevenLabs — elevenlabs.io/docs changelog
            "Scribe v3",
            "Scribe v3 Live",
            "Scribe v3 Live Medical",
            "SFX v3",
            # Meta AI — research.meta.ai
            "Muse Ember",
            # Microsoft — microsoft.ai news
            "MAI-Code-2",
            "MAI-Code-2-Flash",
            "MAI-Transcribe-2.5",
            # Black Forest Labs — docs.bfl.ai release notes
            "FLUX 3.1 Image",
            # ByteDance — seed.bytedance.com launch posts
            "Seedream 5.5",
            "Seed Audio 1.5",
            # Kuaishou — klingai.com user guides
            "Kling 4.0",
            "Kling Image 4.0",
            # Ideogram — ideogram.ai
            "Ideogram 4.6",
            # Pika Labs — pika.art blog
            "Pika H3 Flex",
            # Perplexity — docs.perplexity.ai changelog
            "pplx-decider-v1.3",
            "pplx-decider-flash-v1.3",
            "pplx-embed-v2-context-9b",
            "pplx-embed-v2-context-0.6b",
            # Mistral AI — docs model catalogue + news
            "Mistral Large 4",
            "Mistral Multimodal Embed",
            # Baidu — ernie.baidu.com release page + model card
            "ERNIE 5.5 Flash Base",
            # Tencent — Tencent Hy model cards
            "Hy4",
            "Hy4 flash",
        }
        assert refreshed_models.issubset(MODEL_CORRELATIONS)
        assert len(refreshed_models) == 56
        for name in refreshed_models:
            assert MODEL_CORRELATIONS[name]["release_year"] == 2026, name

        # Parameter counts only where the vendor published them.
        assert faker.ai_parameters_for_model("Muse Spark Open") == "816B total / 42B active"
        assert faker.ai_parameters_for_model("GLM-5.3-Flash") == "320B total / 18B active"
        assert faker.ai_parameters_for_model("North Small Translate") == "218B total / 25B active"
        assert faker.ai_parameters_for_model("Muse Glimmer") == "30B"
        assert faker.ai_parameters_for_model("Falcon-Emirati") == "7B"
        assert faker.ai_parameters_for_model("FLUX 3 Image Klein") == "5.6B"
        assert faker.ai_parameters_for_model("Pika Speech") == "3B"
        assert faker.ai_parameters_for_model("Cohere Parse") == "2.3B"
        assert faker.ai_parameters_for_model("Cohere Transcribe Arabic") == "2B"
        assert faker.ai_parameters_for_model("Falcon-ASR") == "1.6B"
        assert faker.ai_parameters_for_model("EmbeddingGemma 2") == "740M"
        assert faker.ai_parameters_for_model("Claude Haiku 5.5") == "undisclosed"
        assert faker.ai_parameters_for_model("Gemini 4 Argon") == "undisclosed"

    def test_catalog_includes_the_late_december_2026_refresh(self, faker):
        """Pin the models released between the early December refresh and 2026-12-24.

        Each name appears verbatim on the vendor's own changelog, launch post,
        documentation or model card, except that OpenAI hyphenates
        "GPT-Live-1.2" and ByteDance prefixes "Dreamina-Seedance-2.6"; the
        catalogue keeps the form its siblings use. Previews, dated snapshots
        and speed variants were left out.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        refreshed_models = {
            # Anthropic — platform.claude.com model pages
            "Claude Opus 5.6",
            "Claude Sonnet 5.6",
            # OpenAI — developers.openai.com changelog
            "GPT-6.3 Astra",
            "GPT-6.2 Cyber",
            "GPT Live 1.2",
            # Google DeepMind — Gemini API changelog, Gemma releases
            "Gemini Helium",
            "Gemini Decision 2",
            "Gemini Live 1",
            "Gemini Live Duplex 1",
            "Gemini Transcribe 1",
            "Gemini Transcribe Live 1",
            "Gemini Nano Banana 3",
            "Lyria 4",
            "EmbeddingGemma for Biomedicine",
            # Meta AI — research.meta.ai launch posts
            "Muse Ember 1.1",
            "Muse Glimmer 1.5",
            "Muse Realtime Voice",
            "Muse Image 2",
            "Muse Video 2",
            # Alibaba Cloud — Model Studio "newly released models"
            "HappyWan",
            "Qwen-Audio-3.1-Understanding",
            # Cohere — docs.cohere.com changelog
            "Cohere Transcribe 2",
            "Cohere Transcribe 2 Nano",
            "Cohere Parse 5.1",
            # Perplexity — docs.perplexity.ai changelog
            "Perplexity Hydra 1 Flash",
            "Guardian 1 Decider",
            # Black Forest Labs — docs.bfl.ai release notes
            "FLUX 3.1 Video",
            # ElevenLabs — elevenlabs.io/docs changelog
            "Voice Changer v2",
            "Voice Design v4",
            "Dubbing v2.5",
            "Eleven Lipsync",
            # ByteDance — docs.byteplus.com ModelArk
            "Seedance 2.6",
            # Tencent — Tencent Hy model card
            "Hy4.1 flash",
        }
        assert refreshed_models.issubset(MODEL_CORRELATIONS)
        assert len(refreshed_models) == 33
        for name in refreshed_models:
            assert MODEL_CORRELATIONS[name]["release_year"] == 2026, name

        assert faker.ai_parameters_for_model("Hy4.1 flash") == "220B total / 12B active"
        assert faker.ai_parameters_for_model("Muse Glimmer 1.5") == "30B"
        assert faker.ai_parameters_for_model("Cohere Transcribe 2 Nano") == "450M"

    def test_catalog_includes_the_vendors_added_in_december_2026(self, faker):
        """Five vendors joined the catalogue with models checked on their own pages."""
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        added_vendors = {
            "Amazon": {
                "Amazon Nova Multimodal Embeddings",
                "Amazon Nova 2 Sonic",
                "Amazon Nova Lite",
                "Amazon Nova Canvas",
                "Amazon Nova Micro",
                "Amazon Nova Reel",
                "Amazon Nova Sonic",
                "Amazon Nova Pro",
                "Amazon Nova 2.5 Sonic",
                "Amazon Nova 2 Lite",
                "Amazon Nova Premier",
            },
            "MiniMax": {
                "MiniMax Speech 2.8",
                "MiniMax Music 2.6",
                "MiniMax Speech 2.6",
                "MiniMax M2",
                "MiniMax M3.1 Flash",
                "MiniMax Music 3.0",
                "MiniMax M2.5",
                "MiniMax Hailuo 02",
                "MiniMax M2.1",
                "MiniMax M3",
                "MiniMax H3",
                "MiniMax Hailuo 2.3",
                "MiniMax M4",
                "MiniMax M2.7",
                "MiniMax H3 Image",
            },
            "NVIDIA": {
                "Nemotron 3.5 Bolt E2B",
                "Nemotron 3 Nano Omni",
                "Nemotron 3 Super",
                "Nemotron 3.5 Transcribe",
                "Nemotron 3 Ultra",
                "Nemotron 3.5 Embed 8B",
                "Nemotron 3.5 Embed 1B",
                "Nemotron 3.5 Lightning",
                "Nemotron 3.5 Parse",
                "Nemotron 3.5 Bolt E4B",
                "Nemotron 3.5 Rerank 1B",
                "Nemotron 3.5 Decision",
                "Nemotron 3.5 Bolt",
                "Nemotron 3.5 Super VL",
                "Nemotron 3 Nano",
                "Nemotron 3.5 Rerank 8B",
            },
            "Suno": {"Suno v5", "Suno v6", "Suno v6.1-wild", "Suno v6.1", "Suno v4.5-all", "Suno v5.5", "Suno v6-mini", "Suno v6-wild"},
            "Thinking Machines Lab": {"Inkling-Small", "Inkling 2 Small", "Inkling 2 Mini", "Inkling"},
        }

        for company, models in added_vendors.items():
            assert faker.ai_model_for_company(company) in models
            assert {name for name, data in MODEL_CORRELATIONS.items() if data["company"] == company} >= models

        published_parameters = {
            "MiniMax M2": "230B total / 10B active",
            "MiniMax M3": "428B total / 23B active",
            "MiniMax M3.1 Flash": "428B total / 23B active",
            "MiniMax M4": "2.74T total / 66B active",
            "MiniMax H3": "33B",
            "MiniMax H3 Image": "33.1B",
            "Nemotron 3 Nano": "30B total / 3.5B active",
            "Nemotron 3 Nano Omni": "31B total / 3B active",
            "Nemotron 3 Super": "120B total / 12B active",
            "Nemotron 3 Ultra": "550B total / 55B active",
            "Nemotron 3.5 Lightning": "30B total / 3B active",
            "Nemotron 3.5 Super VL": "120B total / 12B active",
            "Nemotron 3.5 Bolt": "74B total / 9B active",
            "Nemotron 3.5 Bolt E4B": "8B",
            "Nemotron 3.5 Bolt E2B": "5B",
            "Nemotron 3.5 Transcribe": "34B total / 4.3B active",
            "Nemotron 3.5 Decision": "8.49B",
            "Nemotron 3.5 Embed 8B": "8.38B",
            "Nemotron 3.5 Embed 1B": "1.55B",
            "Nemotron 3.5 Rerank 8B": "8.38B",
            "Nemotron 3.5 Rerank 1B": "1.55B",
            "Nemotron 3.5 Parse": "631M",
            "Inkling": "975B total / 41B active",
            "Inkling-Small": "276B total / 12B active",
            "Inkling 2 Small": "594B total / 17B active",
            "Inkling 2 Mini": "26.4B total / 3.4B active",
        }
        for name, parameters in published_parameters.items():
            assert faker.ai_parameters_for_model(name) == parameters

    def test_catalog_vocabularies_stay_closed(self, faker):
        """New entries must reuse the established vocabularies.

        The provider's value is that a generated scenario is internally
        coherent, so a one-off modality or task string (a typo, or an invented
        label) is a defect even though nothing else would catch it.
        """
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        modalities = {"audio", "image", "text", "video"}
        architectures = {
            "Diffusion",
            "Hybrid Transformer-SSM",
            "Mixture of Experts",
            "Recurrent Neural Network",
            "State Space",
            "Transformer",
        }

        for name, data in MODEL_CORRELATIONS.items():
            assert set(data["modality"]) <= modalities, name
            assert data["architecture"] in architectures, name
            assert data["tasks"], name

    def test_catalog_omits_unverified_future_models(self, faker):
        from faker_ai.model_correlations import MODEL_CORRELATIONS

        unverified_models = {
            "Claude 5",
            "DALL-E 4",
            "Grok-5",
            "Grok 5",
            "LLaMA 4.1",
            "Stable Diffusion 4",
            "GPT-6",
            "Sora 3",
            "Llama 4 Behemoth",
            "Llama 5",
            "DeepSeek-R2",
            "Veo 4",
            "Imagen 5",
            "Gemini 3.5 Pro",
            "Phi-5",
            "Qwen4",
            "GLM-6",
            "Runway Gen-5",
            "Midjourney v9",
            # The vendor's name is "FLUX 3", which is in the catalogue; the
            # dotted form was a guess before the release.
            "FLUX.3",
            "Ideogram 5",
            "Pika 3.0",
            # "Kimi K3" and "Eleven v4" left this list when their vendors
            # shipped them; both are pinned in the late-September refresh.
            # "Mistral Large 4" (generally available since its October weights
            # release) and "Kling 4.0" (released 2026-11-04) left it the same
            # way; both are pinned in the December refresh. Qwen4 shipped as
            # Qwen4-Max and Qwen4-35B-A3B, so the bare name stays excluded.
        }
        assert MODEL_CORRELATIONS.keys().isdisjoint(unverified_models)


class TestModelScenario:
    def test_model_scenario_random(self, faker):
        scenario = faker.model_scenario()
        assert "model" in scenario
        assert "company" in scenario
        assert "architecture" in scenario
        assert "modality" in scenario
        assert "tasks" in scenario
        assert "parameters" in scenario
        assert "release_year" in scenario

    def test_model_scenario_specific(self, faker):
        scenario = faker.model_scenario("Claude Opus 4.7")
        assert scenario["model"] == "Claude Opus 4.7"
        assert scenario["company"] == "Anthropic"
        assert isinstance(scenario["tasks"], list)

    def test_model_scenario_invalid(self, faker):
        with pytest.raises(ValueError, match="not found"):
            faker.model_scenario("InvalidModel")

    def test_model_scenario_correlation(self, faker):
        for _ in range(20):
            scenario = faker.model_scenario()
            company = faker.ai_company_for_model(scenario["model"])
            assert company == scenario["company"]


class TestAiModelDescription:
    def test_ai_model_description(self, faker):
        desc = faker.ai_model_description("gpt-oss-120b")
        assert "gpt-oss-120b" in desc
        assert "OpenAI" in desc
        assert "120B" in desc

    def test_ai_model_description_random(self, faker):
        for _ in range(10):
            desc = faker.ai_model_description()
            assert isinstance(desc, str)
            assert " by " in desc


class TestCompositeMethods:
    def test_full_ai_model_spec(self, faker):
        spec = faker.full_ai_model_spec("Claude Opus 4.7")
        assert "Claude Opus 4.7" in spec
        assert "Anthropic" in spec
        assert "Transformer" in spec
        assert "undisclosed parameters" in spec

    def test_full_ai_model_spec_random(self, faker):
        for _ in range(10):
            spec = faker.full_ai_model_spec()
            assert isinstance(spec, str)
            assert " by " in spec
            assert "parameters" in spec

    def test_ai_training_run(self, faker):
        run = faker.ai_training_run()
        assert "model" in run
        assert "framework" in run
        assert "dataset" in run
        assert "task" in run

    def test_ai_deployment(self, faker):
        deployment = faker.ai_deployment()
        assert "model" in deployment
        assert "endpoint" in deployment
        assert "status" in deployment
        assert deployment["status"] in ("active", "deployed", "staging", "beta")

    def test_ai_experiment(self, faker):
        experiment = faker.ai_experiment()
        assert "experiment_id" in experiment
        assert "accuracy" in experiment
        assert "loss" in experiment
        assert experiment["experiment_id"].startswith("exp-")


class TestSeeding:
    def test_seeding_reproducibility(self):
        from faker import Faker

        from faker_ai import AiProvider

        fake1 = Faker()
        fake1.add_provider(AiProvider)
        fake1.seed_instance(42)

        fake2 = Faker()
        fake2.add_provider(AiProvider)
        fake2.seed_instance(42)

        assert fake1.ai_model() == fake2.ai_model()
        assert fake1.ai_company() == fake2.ai_company()
        assert fake1.full_ai_model_spec() == fake2.full_ai_model_spec()

    def test_different_seeds_different_results(self):
        from faker import Faker

        from faker_ai import AiProvider

        fake1 = Faker()
        fake1.add_provider(AiProvider)
        fake1.seed_instance(42)

        fake2 = Faker()
        fake2.add_provider(AiProvider)
        fake2.seed_instance(123)

        results1 = [fake1.ai_model() for _ in range(5)]
        results2 = [fake2.ai_model() for _ in range(5)]
        assert results1 != results2
