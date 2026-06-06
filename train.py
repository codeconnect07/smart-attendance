import cv2
import os
import numpy as np
import json


def train_model():

    dataset = "dataset"


    faces = []

    ids = []

    names = {}


    folders = sorted(

        os.listdir(
            dataset
        )

    )


    for student_id, name in enumerate(

        folders

    ):


        folder = os.path.join(

            dataset,

            name

        )


        if not os.path.isdir(
            folder
        ):
            continue


        names[
            str(student_id)
        ] = name


        for file in os.listdir(

            folder

        ):


            path = os.path.join(

                folder,

                file

            )


            img = cv2.imread(

                path,

                0

            )


            if img is None:
                continue


            faces.append(
                img
            )


            ids.append(
                student_id
            )


    if len(faces) < 2:

        print(
            "Need more images"
        )

        return


    recognizer = cv2.face.LBPHFaceRecognizer_create()


    recognizer.train(

        faces,

        np.array(ids)

    )


    recognizer.save(
        "trainer.yml"
    )


    with open(

        "names.json",

        "w"

    ) as f:


        json.dump(

            names,

            f

        )


    print(
        "Training Completed"
    )