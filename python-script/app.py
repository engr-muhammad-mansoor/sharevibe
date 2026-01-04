from rnnoise_wrapper import RNNoise
from flask import Flask, request, jsonify, send_file
from pydub import AudioSegment
import tempfile
import os
import traceback
from rnnoise_wrapper import RNNoise 
app = Flask(__name__)

AudioSegment.converter = r"/usr/bin/ffmpeg"


def is_valid_audio(file_path):
    try:
        audio = AudioSegment.from_file(file_path)
        return True
    except:
        return False


temp_original_name = None
temp_reduced_name = None


@app.after_request
def remove_temporary_files(response):
    global temp_original_name, temp_reduced_name
    try:
        if temp_original_name and os.path.exists(temp_original_name):
            os.remove(temp_original_name)
        if temp_reduced_name and os.path.exists(temp_reduced_name):
            os.remove(temp_reduced_name)
        print("Temporary files removed successfully.")
    except Exception as error:
        print(f"Error removing files: {error}")
    return response


@app.route('/reduce_noise', methods=['POST'])
def reduce_noise():
    global temp_original_name, temp_reduced_name

    if 'file' not in request.files:
        print(request.files)
        return jsonify({'error': 'No file part in the request'}), 400

    file = request.files['file']
    print(f"Received file: {file}")

    if file.filename == '':
        return jsonify({'error': 'No file selected for uploading'}), 400 

    try:
        temp_original = tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(file.filename)[1])
        temp_original_name = temp_original.name
        file.save(temp_original_name)
        os.chmod(temp_original_name, 0o644)
        print(f"Saved original file to: {temp_original_name}")

        file_size = os.path.getsize(temp_original_name)
        print(f"File size: {file_size} bytes")

        if file_size == 0:
            raise ValueError("Uploaded file is empty")

        if not is_valid_audio(temp_original_name):
            raise ValueError("Invalid audio file")

        print("Attempting to load audio file...")
        audio = AudioSegment.from_file(temp_original_name)
        print("Audio file loaded successfully.")

        print("Applying filters...")
        reduced_audio = audio.low_pass_filter(3000).high_pass_filter(100)
        print("Filters applied successfully.")

        temp_reduced = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        temp_reduced_name = temp_reduced.name
        print(f"Exporting reduced audio to: {temp_reduced_name}")
        reduced_audio.export(temp_reduced_name, format='wav')
        print("Reduced audio exported successfully.")

        return send_file(temp_reduced_name, as_attachment=True, download_name='reduced_noise.wav', mimetype='audio/wav')
    except Exception as e:
        print(f"Error processing audio: {str(e)}")
        print("Traceback:")
        print(traceback.format_exc())
        return jsonify({'error': f'Failed to process audio: {str(e)}'}), 500


@app.route('/noise-reduction', methods=['POST'])
def rnn_noise_reduciton():
    file = request.files['file']
    if file and file.filename.endswith('.wav'):
        print("YES WAVE")
        # Save the file to a temporary directory or a specific location
        temp_original = tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(file.filename)[1])
        temp_original_name = temp_original.name
        file.save(temp_original_name)
        os.chmod(temp_original_name, 0o644)
        print(f"Saved original file to: {temp_original_name}")
        denoiser = RNNoise()
        audio = denoiser.read_wav(temp_original_name)
        denoised_audio = denoiser.filter(audio)
        output_file = 'test_denoised_5.wav'
        denoiser.write_wav(output_file, denoised_audio)
        return send_file(output_file, mimetype='audio/wav')


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
