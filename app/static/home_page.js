const ASYMMETRIC_ALGOS = ['rsa', 'elgamal'];

const TRANSLATIONS = {
    ru: {
        title: 'Криптографический сервис',
        manualKeysLabel: 'Ввести ключи вручную',
        btnGenerateKeys: 'Сгенерировать ключи',
        generatingKeys: 'Генерация...',
        subtitle: 'Выберите алгоритм, укажите ключи и обработайте текст',
        algoLabel: 'Алгоритм шифрования',
        algoDes: 'DES (Симметричный)',
        algoTea: 'TEA (Симметричный)',
        algoGost: 'ГОСТ 28147-89 (Симметричный)',
        algoRsa: 'RSA (Асимметричный)',
        algoElgamal: 'ElGamal (Асимметричный)',
        symKeyLabel: 'Секретный ключ (key)',
        symKeyPlaceholder: 'Введите ключ...',
        symKeyHint: 'Используется для шифрования и расшифрования',
        pubKeyLabel: 'Открытый ключ (public_key)',
        pubKeyPlaceholder: 'Введите публичный ключ (для шифрования)...',
        privKeyLabel: 'Закрытый ключ (private_key)',
        privKeyPlaceholder: 'Введите приватный ключ (для расшифрования)...',
        inputLabel: 'Исходный текст или шифротекст',
        inputPlaceholder: 'Введите сообщение...',
        btnEncrypt: 'Зашифровать',
        btnDecrypt: 'Расшифровать',
        resultLabel: 'Результат',
        resultPlaceholder: 'Здесь появится результат работы или сообщение об ошибке...',
        errNoText: 'Ошибка: введите текст для обработки.',
        errNoPubKey: 'Ошибка: для шифрования необходим открытый ключ (public_key).',
        errNoPrivKey: 'Ошибка: для расшифрования необходим закрытый ключ (private_key).',
        errNoSymKey: 'Ошибка: введите секретный ключ (key).',
        processing: 'Обработка...',
        errBadResponse: 'Сервер вернул некорректный ответ (код {status})',
        errServer: 'Ошибка при обработке на сервере',
        errPrefix: 'Ошибка: '
    },
    en: {
        btnGenerateKeys: 'Generate Keys',
        generatingKeys: 'Generating...',
        title: 'Cryptographic Service',
        subtitle: 'Select an algorithm, enter keys, and process text',
        algoLabel: 'Encryption Algorithm',
        manualKeysLabel: 'Enter keys manually',
        algoDes: 'DES (Symmetric)',
        algoTea: 'TEA (Symmetric)',
        algoGost: 'GOST 28147-89 (Symmetric)',
        algoRsa: 'RSA (Asymmetric)',
        algoElgamal: 'ElGamal (Asymmetric)',
        symKeyLabel: 'Secret Key (key)',
        symKeyPlaceholder: 'Enter secret key...',
        symKeyHint: 'Used for both encryption and decryption',
        pubKeyLabel: 'Public Key (public_key)',
        pubKeyPlaceholder: 'Enter public key (for encryption)...',
        privKeyLabel: 'Private Key (private_key)',
        privKeyPlaceholder: 'Enter private key (for decryption)...',
        inputLabel: 'Plaintext or Ciphertext',
        inputPlaceholder: 'Enter message...',
        btnEncrypt: 'Encrypt',
        btnDecrypt: 'Decrypt',
        resultLabel: 'Result',
        resultPlaceholder: 'Result or error message will appear here...',
        errNoText: 'Error: please enter text to process.',
        errNoPubKey: 'Error: public key (public_key) is required for encryption.',
        errNoPrivKey: 'Error: private key (private_key) is required for decryption.',
        errNoSymKey: 'Error: please enter secret key (key).',
        processing: 'Processing...',
        errBadResponse: 'Server returned an invalid response (code {status})',
        errServer: 'Server processing error',
        errPrefix: 'Error: '
    }
};

let currentLang = localStorage.getItem('lang') || 'en';

function t(key) {
    return TRANSLATIONS[currentLang][key] || key;
}

function applyLanguage(lang) {
    currentLang = lang;
    localStorage.setItem('lang', lang);
    document.documentElement.lang = lang;

    const langBtn = document.getElementById('lang-toggle');
    if (langBtn) {
        langBtn.textContent = lang === 'ru' ? 'EN' : 'RU';
    }

    document.querySelectorAll('[data-i18n]').forEach(el => {
        const key = el.getAttribute('data-i18n');
        el.textContent = t(key);
    });

    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
        const key = el.getAttribute('data-i18n-placeholder');
        el.placeholder = t(key);
    });
}

function isAsymmetricAlgo(algo) {
    return ASYMMETRIC_ALGOS.includes(algo);
}

document.addEventListener('DOMContentLoaded', () => {

    const algorithmSelect = document.getElementById('algorithm');
    const symKeysBlock = document.getElementById('symmetric-keys');
    const asymKeysBlock = document.getElementById('asymmetric-keys');
    const langToggleBtn = document.getElementById('lang-toggle');


    const manualKeysToggle = document.getElementById('manual-keys-toggle');
    const publicKeyInput = document.getElementById('public-key');
    const privateKeyInput = document.getElementById('private-key');
    const generateKeysBtn = document.getElementById('generate-keys-btn');

    generateKeysBtn.addEventListener('click', async () => {
        const algorithm = algorithmSelect.value;
        const originalText = generateKeysBtn.textContent;

        generateKeysBtn.disabled = true;
        generateKeysBtn.textContent = t('generatingKeys');

        try {

            const response = await fetch(`/api/generate-keys?algorithm=${algorithm}`);

            const data = await response.json();
            if (!response.ok) {
                throw new Error(data.detail || t('errServer'));
            }


            manualKeysToggle.checked = true;
            publicKeyInput.disabled = false;
            privateKeyInput.disabled = false;

            publicKeyInput.value = data.public_key;
            privateKeyInput.value = data.private_key;

        } catch (error) {
            showResult(`${t('errPrefix')}${error.message}`, true);
        } finally {
            generateKeysBtn.disabled = false;
            generateKeysBtn.textContent = t('btnGenerateKeys');
        }
    });
    function toggleKeyFields() {
        const isAsymmetric = isAsymmetricAlgo(algorithmSelect.value);
        symKeysBlock.classList.toggle('hidden', isAsymmetric);
        asymKeysBlock.classList.toggle('hidden', !isAsymmetric);
    }


    manualKeysToggle.addEventListener('change', () => {
        const isManual = manualKeysToggle.checked;
        publicKeyInput.disabled = !isManual;
        privateKeyInput.disabled = !isManual;
    });

    algorithmSelect.addEventListener('change', toggleKeyFields);
    toggleKeyFields();

    langToggleBtn.addEventListener('click', () => {
        applyLanguage(currentLang === 'ru' ? 'en' : 'ru');
    });

    applyLanguage(currentLang);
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
        showResult(t('errNoText'), true);
        return;
    }

    const payload = {
        algorithm: algorithm,
        text: rawText,
        encryption: Boolean(isEncrypt)
    };

    if (isAsymmetricAlgo(algorithm)) {
        const isManual = document.getElementById('manual-keys-toggle').checked;
        const publicKey = document.getElementById('public-key').value.trim();
        const privateKey = document.getElementById('private-key').value.trim();

        if (isManual) {
            if (isEncrypt && !publicKey) {
                showResult(t('errNoPubKey'), true);
                return;
            }
            if (!isEncrypt && !privateKey) {
                showResult(t('errNoPrivKey'), true);
                return;
            }
            payload.public_key = publicKey;
            payload.private_key = privateKey;
        }


    }
    else {
        const symKey = document.getElementById('sym-key').value.trim();

        if (!symKey) {
            showResult(t('errNoSymKey'), true);
            return;
        }
        payload.key = symKey;
    }


    showResult(t('processing'), false);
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
            throw new Error(t('errBadResponse').replace('{status}', response.status));
        }

        if (!response.ok) {
            throw new Error(data.detail || t('errServer'));
        }

        showResult(data.result, false);

    } catch (error) {
        showResult(`${t('errPrefix')}${error.message}`, true);
    } finally {
        setButtonsDisabled(false);
    }
}
