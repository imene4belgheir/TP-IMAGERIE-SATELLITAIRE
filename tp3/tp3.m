%read images
image = im2gray(imread('imag sat\NaturalColorImages.jpg'));
% apply filters%
%prewitt
gx=[-1 0 1; -1 0 1; -1 0 1];
gy=[-1 -1 -1; 0 0 0; 1 1 1];
