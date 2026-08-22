# RightsRadar Music Dataset Provenance

## RightsRadar

Creates a provenance manifest for music datasets, recording source, license, consent status, and permitted machine-learning uses before training begins.

```mermaid
flowchart LR
A[Music input] --> M[Analysis engine] --> R[Actionable music insight] --> C[Creator control]
```

## Run

```bash
python run.py
```

Creates `artifacts/provenance_report.json`. All demo values are synthetic and no copyrighted recordings or lyrics are included. The project is an educational music-technology prototype, not legal, medical, acoustic-certification, or professional production advice.

## License

MIT
