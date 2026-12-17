# Traffic Sign Reader: project plan

**What we're making:** a web page where someone uploads a road photo and our neural network says which traffic sign is in it.

**Demo:** Friday, December 18, 8:10 AM, in class. We're only graded after the demo, so the app must be online before class.
**Documents due:** Friday, December 18, 11:59 PM.
**Worth:** 25 points, group of 2.

**Teammate A (notebook and models):** add name
**Teammate B (app, README and repo):** add name

## Where we are

Last updated: Thursday, December 17. Tick a box when a task is finished.

- [x] Dataset chosen: Tiny LISA Traffic Signs, 900 photos, 9 kinds of sign
- [x] Data loads in Google Colab
- [ ] Data cleaned and checked (in progress)
- [ ] First models trained (drafted, not run yet)
- [ ] Test page online
- [ ] Real app online
- [ ] README finished

## How it works

1. **Photo:** a visitor uploads a road photo.
2. **Find the sign:** the visitor marks the sign with sliders. If we have time, a second network will do this step.
3. **Cut it out:** the sign is cropped and enlarged, because signs are tiny in these photos.
4. **Read it:** our network picks one of the 9 signs and says how sure it is.

We train three versions of the reading network and compare them: a small one built from scratch, one that reuses a network already trained on millions of images (MobileNetV2), and a fine-tuned version of that one.

## What has to get done

This is the complete project. It covers everything in the brief, even without the extras below.

| Order | Task | Who | Time | Finished when |
|---|---|---|---|---|
| 1 | Clean the data, make charts, split the photos | A | 1 h | Every sign appears in training, validation and test |
| 2 | Put a small test page online | B | 45 min | The link opens on a phone |
| 3 | Connect MLflow and train the small network | A | 1 h | The run shows up on DagsHub |
| 4 | Start the README | B | 30 min | Everything is written except the results |
| 5 | Train the two MobileNetV2 versions | A | 45 min | Three models can be compared on DagsHub |
| 6 | Test the best model on unseen photos | A | 45 min | We have a test score and a chart of its mistakes |
| 7 | Save the model and put the real app online | Both | 1 h 30 | A new photo gets an answer on the live page |
| 8 | Finish the README and tidy the repo | B | 30 min | Results and links are filled in |
| 9 | Rehearse and record a backup video | Both | 30 min | Each of us can explain the other's part |

Tasks 1 and 2 can happen at the same time, and so can 3 and 4. Task 7 needs the finished model from task 6.

## Decision point: Thursday, about 5 PM

If tasks 1 to 9 aren't nearly finished by then, we skip the extras and polish what we have.

**Extras, only if there's time:**

- [ ] A second network that finds the sign by itself (about 2.5 hours)
- [ ] One experiment, such as larger crops, compared with our best run (30 minutes)

## Friday

- [ ] **7:15 AM:** open the app and try one photo. Free apps go to sleep when nobody visits for 12 hours.
- [ ] **8:10 AM:** demo, with the app, DagsHub and GitHub open in three tabs.
- [ ] **After class:** submit the notebook and Python files, the GitHub link and the app link. Open both links in a private window first.

## Where everything lives

| Place | What it's for |
|---|---|
| Google Colab | Writing and running the notebook |
| GitHub (this repo) | Every finished file |
| DagsHub with MLflow | A record of each training run and its scores |
| Streamlit Community Cloud | Hosting the live app |

## Working together

- Only one person edits the notebook at a time. Send a message before you start and when you stop.
- Save the notebook to GitHub after every session. Colab doesn't do it for us.
- Never put passwords or access keys in this repo.
- If you're stuck for more than 10 minutes, ask.

## What could go wrong

| Risk | What we do about it |
|---|---|
| Some photos are nearly identical, which can make the score look better than it is | Keep look-alike photos together, so none are in both training and test |
| The app won't go online | Put a small test page online early, while there's time to fix it |
| The network confuses 25 and 35 speed limit signs | Check that pair in the mistakes chart and talk about it in the demo |
| The classroom Wi-Fi fails | Play the backup video |

## What we both need to be able to explain

- Why we reused a network that was already trained
- Why look-alike photos have to stay together
- What MLflow records, and how it helped us choose a model
- Which signs get mixed up, and why
- What the app can't do: it knows 9 signs and expects one sign per photo
