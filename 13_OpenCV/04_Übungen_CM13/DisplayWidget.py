import ipywidgets as widgets
import threading
import cv2
from IPython.display import display


class DisplayWidget:
    """DisplayWidget, which streams a video from webcam and in additions allows to show a transformed version of each frame"""

    def __init__(
        self, transformer=("no transformer", lambda x: (x, "no info")), size=(320, 240), scalingFactor=1, source=0
    ):
        """
        Arguments:
            transformer: tuple of name of transformer function as str and transformer function
            transformer function: function which receives a single frame as nd.array and returns a tuple containing
                                1. a np.array describing the transformed frame and 2. a str describing e.g. some metrics of the transformed frame
                                The default transformer returns the frame original itself.
            size: tuple describing height and width of the frame, which is shown. see also scalingFactor
            scalingFactor: additional scaling factor applied to size
        """
        self.imageSize = (int(size[0] * scalingFactor), int(size[1] * scalingFactor))
        self.transformer = transformer[1]
        self.description = transformer[0]
        # print(self.description)
        # Elements which out together the widget
        self.image = widgets.Image()  # original image
        self.image_edited = widgets.Image()  # transformed image
        self.text = widgets.Text(value="", description="Info:", disabled=False, width="auto")  # text field
        # button for stopping and playing the video stream
        self.stopButton = widgets.ToggleButton(value=True, description="Pause", disabled=False, icon="pause")
        # functionality of the stopButton, executed if button is pressed

        def observe_stopButton(change):
            # print(change)
            if self.stopButton.value is False:
                self.stopButton.description = "Play"
                self.stopButton.icon = "play"
            else:
                self.stopButton.description = "Pause"
                self.stopButton.icon = "pause"

        self.stopButton.observe(observe_stopButton)
        # button for closing the widget
        self.closeButton = widgets.ToggleButton(
            value=True, description="Close Display", disabled=False, icon="times-circle"
        )
        # functionality of the closeButton, executed if button is pressed

        def observe_closeButton(change):
            self.close()

        self.closeButton.observe(observe_closeButton)

        # Layout: describes the position of the single elements
        self.layout = widgets.VBox(
            [
                widgets.HBox(
                    [
                        widgets.HTML(value="<b>Display</b> {}".format(str(self.imageSize))),
                    ]
                ),
                widgets.HBox(
                    [
                        widgets.VBox(
                            [
                                widgets.HTML(value="<b>Original</b>"),
                                self.image,
                            ]
                        ),
                        widgets.VBox(
                            [
                                widgets.HTML(value="<b>Transformed by </b>{}".format(self.description)),
                                self.image_edited,
                            ]
                        ),
                    ]
                ),
                widgets.HBox([self.stopButton, self.closeButton, self.text]),
            ]
        )
        display(self.layout)  # shows the layout
        # update of video date as a thread
        self.thread = threading.Thread(target=self.run)
        self.start()  # starts thread

    def run(self):
        """function running as thread providing the update of the images"""
        self.cap = cv2.VideoCapture(0)
        while self.flag:
            if self.stopButton.value is True:
                _, frame = self.cap.read()
                if frame is None:
                    continue
                frame = cv2.resize(frame, self.imageSize, interpolation=cv2.INTER_AREA)
                _, jpg = cv2.imencode(".jpeg", frame)
                self.image.value = jpg.tobytes()
                frame_transformed, info = self.transformer(frame)
                _, jpg_transformed = cv2.imencode(".jpeg", frame_transformed)
                self.image_edited.value = jpg_transformed.tobytes()
                self.text.value = info
            else:
                pass
        print("Thread finished")

    def close(self):
        """closes the widget and releases the camera"""
        self.flag = False
        self.cap.release()
        self.layout.close()

    def start(self):
        """starting the thread for video"""
        self.flag = True
        self.thread.start()
