# Hydrological-Modeling
Hydrological Modeling project focuses on implementing the Soil Conservation Service Curve Number (SCS-CN) method, the most widely used approach for estimating direct runoff from rainfall. It works on translating the mathematical formula into Python code, handle physical boundary conditions, and perform parameter sensitivity analysis.

## Project Objectives

- Implement the SCS-CN runoff calculation formula in Python
- Handle physical boundary conditions correctly
- Validate hydrological constraints
- Perform sensitivity analysis for different Curve Number (CN) values
- Visualize runoff behavior under varying rainfall and land-use conditions
- Analyze rainfall-runoff relationships using time-series data


## SCS-CN Method

### Potential Maximum Retention

S = (25400 / CN) - 254

### Initial Abstraction

Ia = 0.2 × S

### Runoff Equation

Q = (P - Ia)² / (P - Ia + S)

Where:

- **Q** = Runoff depth (mm)
- **P** = Rainfall depth (mm)
- **S** = Potential maximum retention (mm)
- **Ia** = Initial abstraction (mm)
- **CN** = Curve Number

### Physical Constraints

- If P < Ia, then Q = 0
- Runoff cannot exceed rainfall (Q ≤ P)
- Runoff cannot be negative
- CN must remain within valid limits


## Project Structure

```text
.
├── scscn_runoff.py
├── test_scscn.py
├── sensitivity_analysis.py
├── rainfall_runoff_analysis.py
├── rainfall_data.csv
├── runoff_comparison.png
├── rainfall_runoff_timeseries.png
├── prompt_log.md
├── requirements.txt
└── README.md
```


## Features

### Runoff Calculation

Implements the complete SCS-CN runoff model with:

- Type hints
- Documentation
- Error handling
- Physical validation checks

### Automated Testing

Comprehensive pytest test suite covering:

- Zero rainfall conditions
- Initial abstraction threshold
- Typical runoff scenarios
- CN boundary cases
- Physical constraints
- Invalid input handling

### Sensitivity Analysis

Evaluates runoff response for multiple CN values:

- CN = 60
- CN = 70
- CN = 80
- CN = 90
- CN = 95
- CN = 100

Generated plots demonstrate how increasing imperviousness leads to higher runoff generation.

### Rainfall-Runoff Time Series Analysis

Uses rainfall data from a CSV file and:

- Computes runoff for each rainfall event
- Visualizes rainfall and runoff together
- Demonstrates threshold behavior caused by initial abstraction
- Provides summary statistics


## Installation

Clone the repository:

```bash
git clone https://github.com/Qaiseu/Hydrological-Modeling.git
cd Hydrological-Modeling
```

Install dependencies:

```bash
pip install -r requirements.txt
```


## Running the Project

### Run Sensitivity Analysis

```bash
python sensitivity_analysis.py
```

Outputs:

- CN vs Runoff plot
- Rainfall vs Runoff comparison plot
- runoff_comparison.png

### Run Rainfall-Runoff Analysis

```bash
python rainfall_runoff_analysis.py
```

Outputs:

- Rainfall and runoff time-series plot
- rainfall_runoff_timeseries.png

### Run Tests

```bash
pytest test_scscn.py -v
```


## Results

### Sensitivity Analysis

The results show a strong positive relationship between Curve Number and runoff generation. Higher CN values represent more impervious surfaces, resulting in reduced infiltration and increased runoff.

### Rainfall-Runoff Analysis

The time-series analysis demonstrates the threshold behavior of the SCS-CN method. Small rainfall events may produce no runoff when precipitation remains below the initial abstraction threshold. Larger rainfall events generate increasing runoff while respecting physical constraints.

---

## Author
Qais Douae — 3125999076 — Xi'an Jiaotong University — 2026
