"""Brazil's timeline (Brazil_plan.md; on the data-driven engine 2026-12-19): how today's states formed, from the first
captaincies to the 1988 constitution. The years are the part cards' (data/br-parts.json)."""
from timelines._info import self_years

TITLE = "How Brazil's states formed"
KIND = "parts"
MAP = "br"
GROUP = "country"
SUBJECTS = ["BRA"]
MIN, MAX = 1534, 1988
PARTS = self_years("br-parts.json")
STOPS = [
    (1534, "The first captaincies: Bahia, Maranhão and Pernambuco"), (1565, "Rio de Janeiro founded"),
    (1616, "Grão-Pará, at the mouth of the Amazon"), (1709, "São Paulo"), (1720, "Minas Gerais, in the gold rush"),
    (1748, "Goiás and Mato Grosso"), (1760, "Rio Grande do Sul"), (1799, "Ceará and Paraíba split off"), (1810, "Espírito Santo"),
    (1811, "Piauí"), (1817, "Alagoas and Rio Grande do Norte split off"), (1820, "Sergipe"), (1821, "Santa Catarina"),
    (1850, "Amazonas"), (1853, "Paraná"), (1960, "Brasília, the new capital: the Federal District"), (1962, "Acre becomes a state"),
    (1979, "Mato Grosso do Sul splits from Mato Grosso"), (1982, "Rondônia becomes a state"),
    (1988, "The new constitution: Amapá, Roraima and Tocantins"),
]
CREDIT = ""
PREV, NEXT = "Previous state to join", "Next state to join"
