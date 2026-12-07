# chemeng-toolkit

A practical open-source calculation toolkit for chemical engineers, aimed at Master's-level graduates working in UK petrochemical and process facilities.

Core calculations run entirely locally. Optional Grok API integration provides clear explanations of results, assumptions, and safety considerations — useful for learning or for documenting hand calculations.

## A note on how this was put together

This started as a collection of the calculations I kept rewriting in spreadsheets or notebooks when I was supporting early studies and HAZOP prep. I pulled the ones that come up most often for a graduate engineer in a petrochemical plant and put them in one place so the units and assumptions are at least written down.

Nothing here replaces a proper process simulator, the relevant API/ISO standards, or a competent engineer’s review. The safety-related bits are especially rough – use them to know what questions to ask, not to size equipment.

If you spot a better correlation or a unit that is still wrong in your plant, feel free to fix it.

## Installation

```bash
git clone https://github.com/lendersauteurs0x/chemeng-toolkit.git
cd chemeng-toolkit
pip install -r requirements.txt
```

## Quick start

```bash
# Material balance
python -m chemeng_toolkit.cli material-balance \
  --in '{"feed":1000,"recycle":250}' \
  --out '{"product":920,"purge":330}'

# With Grok explanation
export XAI_API_KEY=your_key_here
python -m chemeng_toolkit.cli column-diameter \
  --vapor-flow 5.0 --vapor-density 4.5 --liquid-density 700 --explain
```

## Licence

MIT — see LICENSE.

## Disclaimer

All calculations are simplified for transparency and education. They are not a substitute for validated process simulation software, detailed design calculations, or review by a competent engineer.
