%% === Étape 1 : Lecture et affichage des images satellitaires (niveaux de gris) ===

TM1 = im2gray(imread('images\TM1.bmp'));
TM2 = im2gray(imread('images\TM2.bmp'));
TM3 = im2gray(imread('images\TM3.bmp'));
TM4 = im2gray(imread('images\TM4.bmp'));
TM5 = im2gray(imread('images\TM5.bmp'));
TM7 = im2gray(imread('images\TM7.bmp'));

% Affichage en niveaux de gris
figure('Name','Étape 1 : Bandes TM en niveaux de gris');
subplot(2,3,1), imshow(TM1, []), title('Bande TM1');
subplot(2,3,2), imshow(TM2, []), title('Bande TM2');
subplot(2,3,3), imshow(TM3, []), title('Bande TM3');
subplot(2,3,4), imshow(TM4, []), title('Bande TM4');
subplot(2,3,5), imshow(TM5, []), title('Bande TM5');
subplot(2,3,6), imshow(TM7, []), title('Bande TM7');

%% === Étape 2 : Composition couleur ===
% A - TM3 (Rouge), TM2 (Vert), TM1 (Bleu)

% S’assurer que les tailles sont identiques
[m1,n1] = size(TM1);
[m2,n2] = size(TM2);
[m3,n3] = size(TM3);
m = min([m1 m2 m3]);
n = min([n1 n2 n3]);

TM1 = imresize(TM1, [m n]);
TM2 = imresize(TM2, [m n]);
TM3 = imresize(TM3, [m n]);

% Normalisation entre 0 et 1
TM1 = mat2gray(TM1);
TM2 = mat2gray(TM2);
TM3 = mat2gray(TM3);

% Création de l’image couleur (composition)
RGB = cat(3, TM3, TM2, TM1);

% Affichage du résultat
figure('Name','Étape 2 : Composition Couleur');
imshow(RGB);
title('Composition couleur : TM3 (R) - TM2 (G) - TM1 (B)');

% Sauvegarde
imwrite(RGB, 'composition_TM3_TM2_TM1.bmp');
disp('? Image sauvegardée : composition_TM3_TM2_TM1.bmp');
