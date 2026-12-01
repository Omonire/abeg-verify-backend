from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    NAFDAC_BASE_URL = os.getenv("NAFDAC_BASE_URL", "https://greenbook.nafdac.gov.ng/")
    NAFDAC_TIMEOUT = float(os.getenv("NAFDAC_TIMEOUT", "15"))
    NAFDAC_MAX_RESULTS = int(os.getenv("NAFDAC_MAX_RESULTS", "10"))
