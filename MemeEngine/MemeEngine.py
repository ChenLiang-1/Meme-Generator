from PIL import Image, ImageDraw, ImageFont
import os
import time
import random


class MemeEngine():
    """Create meme images by adding quotes to images.
    Attributes:
        out_path {str} -- the desired location for the output image.
    """

    def __init__(self, out_path):
        self.out_path = out_path

    def make_meme(self, img_path, quote, width=500):
        """Adding text to image.

        Arguments:
            img_path {str} -- the file location for the input image.
            quote {QuoteModel} -- Quote model with body and author.
            width {int} -- The pixel width value. Default=500.
        Returns:
            str -- the file path to the output image.
        """
        img = self.caption(quote, self.resizing(
            self.image_loading(img_path), width))
        return self.save(img, self.output_path(img_path))

    def image_loading(self, img_path):
        """Load an image.

        Arguments:
            img_path {str} -- the file location for the input image.
        Returns:
            PIL.Image -- image object"""
        try:
            return Image.open(img_path)
        except Exception:
            raise Exception('Invalid image path')

    def resizing(self, img, width=500):
        """Resize an image.

        Arguments:
            img {PIL.Image} -- Image object
            width {int} -- target width if image is too big.
        Returns:
            img_resized {PIL.Image} -- Resized image object.
        """
        self.width = float(img.size[0])
        self.height = float(img.size[1])
        if self.width > width:
            ratio = width/self.width
            self.height = int(ratio*float(img.size[1]))
            img = img.resize((width, self.height), Image.NEAREST)
        return img

    def caption(self, quote, img):
        """Add caption on an image.

        Arguments:
            quote {QuoteModel} -- Quote model
            img {PIL.Image} -- the image object
        Returns:
            img_{PIL.Image} -- the generated image
        """
        words = str(quote).replace('\u2019', "'").replace('\ufeff', '')
        draw = ImageDraw.Draw(img)
        font = ImageFont.load_default()
        draw.text((random.uniform(0, self.width*0.6), random.uniform(0,
                  self.height*0.9)), words, fill='white', font=font)
        return img

    def output_path(self, img_path):
        """Generate an output path for the image.

        Arguments:
            img_path {str} -- input image path
        Returns:
            out_path {str} -- output image path
        """
        timestamp = str(int(time.time()))
        file_name = os.path.basename(img_path).split('.')[0]
        out_path = f'{self.out_path}/{file_name}_{timestamp}.png'
        return out_path

    def save(self, img, out_path):
        """Save the output image

        Arguments:
            img {PIL.Image} -- output image object
            out_path {str} -- output image path
        Returns:
            out_path {str} -- output image path
        """
        img.save(out_path, format='PNG')
        return out_path
