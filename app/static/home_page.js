const ASYMMETRIC_ALGOS = ['rsa', 'elgamal'];

function isAsymmetricAlgo(algo) {
    return ASYMMETRIC_ALGOS.includes(algo);
}

document.addEventListener('DOMContentLoaded', () => {
    const algorithmSelect = document.getElementById('algorithm');
    const symKeysBlock = document.getElementById('symmetric-keys');
    const asymKeysBlock = document.getElementById('asymmetric-keys');

    function toggleKeyFields() {
        const isAsymmetric = isAsymmetricAlgo(algorithmSelect.value);
        symKeysBlock.classList.toggle('hidden', isAsymmetric);
        asymKeysBlock.classList.toggle('hidden', !isAsymmetric);
    }

    algorithmSelect.addEventListener('change', toggleKeyFields);
    toggleKeyFields();
});

function showResult(text, isError = false) {
    const resultOutput = document.getElementById('result-output');
    resultOutput.value = text;
    resultOutput.classList.toggle('error', isError);
}

function setButtonsDisabled(disabled) {
    document.querySelectorAll('.button-group button').forEach(btn => {
        btn.disabled = disabled;
    });
}

async function processCrypto(isEncrypt) {
    const algorithm = document.getElementById('algorithm').value;
    const rawText = document.getElementById('input-text').value;

    if (!rawText.trim()) {
        showResult('Ошибка: введите текст для обработки.', true);
        return;
    }

    const payload = {
        algorithm: algorithm,
        text: rawText,
        encryption: Boolean(isEncrypt)
    };

    if (isAsymmetricAlgo(algorithm)) {
        const publicKey = document.getElementById('public-key').value.trim();
        const privateKey = document.getElementById('private-key').value.trim();

        if (isEncrypt && !publicKey) {
            showResult('Ошибка: для шифрования необходим открытый ключ (public_key).', true);
            return;
        }
        if (!isEncrypt && !privateKey) {
            showResult('Ошибка: для расшифрования необходим закрытый ключ (private_key).', true);
            return;
        }

        payload.public_key = publicKey;
        payload.private_key = privateKey;
    } else {
        const symKey = document.getElementById('sym-key').value.trim();

        if (!symKey) {
            showResult('Ошибка: введите секретный ключ (key).', true);
            return;
        }
        payload.key = symKey;
    }

    showResult('Обработка...', false);
    setButtonsDisabled(true);

    try {
        const response = await fetch('/api/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        let data;
        try {
            data = await response.json();
        } catch {
            throw new Error(`Сервер вернул некорректный ответ (код ${response.status})`);
        }

        if (!response.ok) {
            throw new Error(data.detail || 'Ошибка при обработке на сервере');
        }

        showResult(data.result, false);

    } catch (error) {
        showResult(`Ошибка: ${error.message}`, true);
    } finally {
        setButtonsDisabled(false);
    }
}

