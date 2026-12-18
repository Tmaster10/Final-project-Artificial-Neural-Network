## Final-project-Artificial-Neural-Network (Traffic sign reader)

The final assignment for the artificial neural network by Ted Njoroge and Faizan Rahman

Link to the app: https://final-project-artificial-neural-network-udjpbd8mfflrmvkcvylfdh.streamlit.app/

For our project, we will be building a object detection application that is trainied on US traffic signs in roads using the neural network and deep learning methods

## How it work
1. Either use one of the examples provided or upload the road photo
2. A box will goes around the edges of the sign. You can move with the slide or let the finder model place it
3. The app will crop the image
4. The classifier model will determine which of the 9 sign it is

## Data
How dataset came from the LISA Traffic Sign Dataset("https://www.kaggle.com/datasets/mmontiel/tiny-lisa-traffic-sign-detection-dataset/data") - 900 photos, 9 signs
The Split is: 607 training, 145 validation, 148 test. The lookalike photo stay in the same  part

## Results
We have built three different networks to try to find the best model, here are the results from them.
| Network | Validation | Test | In the app? |
|---|---|---|---|
| Small CNN (baseline) | 71.7% | not run | No |
| MobileNetV2, frozen | 86.2% | not run | No |
|**MobileNetV2, fine-tuned**  | **91.7%** | **85.8%** |  **Yes**  |
| Finder | - | good box in 68.2 % of photos | **Yes** |

With the finder and the classifier together, we will able to get 60.8% of the test photos are fully right.
Score are from the final network. The app's models came from the same runs

## Tracking 
The training runs are logged with Mlflow on Dagshub
https://dagshub.com/Tmaster10/Final-project-Artificial-Neural-Network/settings/collaboration

# Files
- 'Final_project_ANN.ipynb' : the completed notebook
- 'app.py': the Streamlit app
- 'app_files/models/': the two trained model
- 'app_files/examples/': 9 test photos
- 'requirements.txt': libraries for the app
- 'requirement-training.txt': libraries for the notebook

## Run the app (Python 3.13)
```bash
git clone https://github.com/Tmaster10/Final-project-Artificial-Neural-Network.git
cd Final-project-Artificial-Neural-Network
pip install -r requirements.txt
streamlit run app.py
```

## Retrain
Recommend to open the notebook in Google Colab with the T4 GPU. Save your own Dagshub token in Colab's Secrets as 'Dagshub_token' , change the DagsHub user name and repo name to yours, then run all cells.

## Limits
- Right now, it only knows 9 signs and finds a sign per photo
- It is a model that focus on classification, thus it focus on identity the sign, it doesn't have a background/non-sign state
- The finder can miss small signs

## Credits
**Dataset**: Tiny LISA (Kaggle). Pretrained network: MobileNetV2, trained on ImageNet.

**Acknowledgements**: Lopez-Montiel, U. Orozco-Rosas, M. Sánchez-Adame, K. Picos and O. H. M. Ross, "Evaluation Method of Deep Learning-Based Embedded Systems for Traffic Sign Detection," in IEEE Access, vol. 9, pp. 101217-101238, 2021, doi: 10.1109/ACCESS.2021.3097969

**AI declaration**: AI assistance including Claude and Google Gemini were used in the proceeds in developing this End-to-End model
