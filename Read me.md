

---

```markdown
#  Customer Analytics Pipeline (Dockerized)

##  Overview
This project implements a complete **customer data analytics pipeline** using Python and Docker.  
The pipeline processes raw customer data, performs preprocessing, generates insights, visualizes data, and applies clustering techniques.

The entire workflow is fully automated and reproducible inside a Docker container.

---

##  Technologies Used
- Python 3.11
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Docker

---

##  Project Structure
```

customer-analytics/
│
├── Dockerfile
├── ingest.py
├── preprocess.py
├── analytics.py
├── visualize.py
├── cluster.py
├── summary.sh
├── dataset.csv
├── README.md
└── results/

```

---

##  Pipeline Execution Flow
The pipeline is fully automated and runs in the following sequence:

```

ingest.py → preprocess.py → analytics.py → visualize.py → cluster.py

````

Each script calls the next one automatically.

---

##  Steps Performed

### 1. Data Ingestion
- Reads dataset from input file
- Saves it as `data_raw.csv`

### 2. Data Preprocessing
- Removes duplicates
- Handles missing values
- Encodes categorical variables
- Scales numerical features
- Applies PCA (dimensionality reduction)
- Performs discretization (segmentation)
- Saves output as `data_preprocessed.csv`

### 3. Analytics
- Generates insights such as:
  - Average PC1
  - Most common segment
  - Maximum PC1 value
- Saves results into:
  - `insight1.txt`
  - `insight2.txt`
  - `insight3.txt`

### 4. Visualization
- Generates:
  - Histogram
  - Correlation Heatmap
- Saves output as:
  - `summary_plot.png`

### 5. Clustering
- Applies K-Means clustering
- Outputs number of samples per cluster
- Saves results in:
  - `clusters.txt`

---

##  Docker Usage

###  Build Image
```bash
docker build -t customer-analytics .
````

###  Run Container

```bash
docker run -it --name my-container customer-analytics
```

###  Execute Pipeline

```bash
bash summary.sh
```

---

##  Export Results to Host Machine

```bash
docker cp my-container:/app/pipeline/results .
```

---

##  Output Files

All results are stored inside the `results/` folder:

* `data_raw.csv`
* `data_preprocessed.csv`
* `insight1.txt`
* `insight2.txt`
* `insight3.txt`
* `clusters.txt`
* `summary_plot.png`

---

##  Sample Output

Example insights:

* Average PC1 value
* Most common customer segment
* Cluster distribution

---

##  Team Members

* Mohamed Gamal Elmorsy 
* Mohamed Amr Mohamed 


---

##  Notes

* The pipeline is fully reproducible inside Docker.
* No manual intervention is required.
* Each step automatically triggers the next.

---

##  Bonus

* Docker image can be pushed to Docker Hub
* Project can be uploaded to GitHub with this README

---

##  Conclusion

This project demonstrates a complete **end-to-end data pipeline** including:

* Data processing
* Machine learning
* Visualization
* Automation using Docker

````





```bash
Mohamed Gamal Elmorsy 
```




