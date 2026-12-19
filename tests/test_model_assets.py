import os
from pathlib import Path
import unittest
from unittest.mock import patch

from huggingface_hub.errors import LocalEntryNotFoundError

from flux3_image_klein_studio.model_assets import GGUF_FILES, GGUF_NOTICES, gguf_assets


class ModelAssetTests(unittest.TestCase):
    def test_old_offline_cache_works_without_notice_files(self):
        notices = {file for _, _, file in GGUF_NOTICES}

        def load(repo, file, **options):
            self.assertTrue(options["local_files_only"])
            self.assertFalse(options["token"])
            if file in notices:
                raise LocalEntryNotFoundError("Notice was absent in the old cache")
            return str(Path("cache", repo, file))

        with (
            patch.dict(os.environ, {"STUDIO_GGUF_MODEL_DIR": ""}),
            patch("huggingface_hub.hf_hub_download", side_effect=load),
        ):
            assets = gguf_assets(offline=True)
        self.assertEqual(assets.keys(), GGUF_FILES.keys())

    def test_new_cache_acquires_attribution_before_weights(self):
        with (
            patch.dict(os.environ, {"STUDIO_GGUF_MODEL_DIR": ""}),
            patch("huggingface_hub.hf_hub_download", return_value="cached") as load,
        ):
            assets = gguf_assets(offline=False)
        expected = [*GGUF_NOTICES, *GGUF_FILES.values()]
        self.assertEqual(
            [(repo, file, revision) for repo, revision, file in expected],
            [(*call.args, call.kwargs["revision"]) for call in load.call_args_list],
        )
        self.assertEqual(assets.keys(), GGUF_FILES.keys())
