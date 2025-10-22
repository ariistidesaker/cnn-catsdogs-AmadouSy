# TP CNN From Scratch vs Transfer Learning (Cats vs Dogs)

Objectif : Comparer un CNN from scratch et un en transfer learning pour classer chats/chiens.

## Environnement
pip install -r requirements.txt

## Données
- Extrayez dans Cat_Dog_data/train/ et test/.
- Le code organise automatiquement cats/dogs et split train/val.

## Entraîner
Ouvrez notebook.ipynb et exécutez tout.
- From Scratch : epochs=20, batch=32, optim=Adam/SGD, lr=0.001/0.01, dropout=0.5, BN après conv, StepLR.
- Transfer Learning : ResNet18, fine-tune layer4+fc, epochs=15, même optim/lr/scheduler.

## Évaluer
Le code recharge 'model_scratch_best.pth' et 'model_tl_best.pth' pour éval sur val.

## Résultats
(Ajoute tes courbes de TensorBoard ici, ex: screenshots)

- Scratch (Adam) : Val Acc ~0.78, Precision ~0.77, Recall ~0.78. Converge lentement, overfit possible.
- TL (Adam) : Val Acc ~0.96, Precision ~0.96, Recall ~0.96. Converge vite (transfert aide).

Comparaison : TL est plus performant/rapide grâce aux features pré-apprises. Scratch sensible au LR.

## Limites & Améliorations
- Limites : Dataset petit, risque overfit.
- Améliorations : Plus d'augmentation, ensemble learning, plus de données.

## License
MIT