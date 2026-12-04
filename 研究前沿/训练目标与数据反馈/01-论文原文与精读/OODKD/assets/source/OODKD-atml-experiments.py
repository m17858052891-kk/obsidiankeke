# CELL 1
import os
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

dataset_path = '/kaggle/input/cue-conflict/'

transform = transforms.Compose([
    transforms.Resize((224, 224)), 
    transforms.ToTensor(),        
    transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5]) 
])

dataset = datasets.ImageFolder(root=dataset_path, transform=transform)
data_loader = DataLoader(dataset, batch_size=32, shuffle=True, num_workers=2)
print(f"Class names: {dataset.classes}")

for images, labels in data_loader:
    print(f"Batch of images: {images.shape}")
    print(f"Batch of labels: {labels}")
    break

# CELL 4
import torch
from torch import nn
from torchvision.models import vit_b_16

class ViTModel(nn.Module): 
    def __init__(self, num_classes, pretrained=True):
        super(ViTModel, self).__init__()
        self.model = vit_b_16(pretrained=pretrained)
        
        for param in self.model.parameters():
            param.requires_grad = False
            
        in_features = self.model.heads.head.in_features
        self.model.heads.head = nn.Linear(in_features, num_classes)
        for param in self.model.heads.head.parameters():
            param.requires_grad = True

    def forward(self, x):
        return self.model(x)

    def get_model(self):
        return self.model

# num_classes = 10 
# vit_model = ViTModel(num_classes=num_classes, pretrained=True)
# model_instance = vit_model.get_model()
# print(model_instance)

# CELL 6
import torch
from torchvision import models
import torch.nn as nn

class ResNet50Model(nn.Module):
    def __init__(self, num_classes, pretrained=True):
        super(ResNet50Model, self).__init__()
        if pretrained:
            self.model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
        else:
            self.model = models.resnet50(weights=None)
        for param in self.model.parameters():
            param.requires_grad = False
        in_features = self.model.fc.in_features
        self.model.fc = nn.Linear(in_features, num_classes)
        for param in self.model.fc.parameters():
            param.requires_grad = True

    def forward(self, x):
        return self.model(x)

    def get_model(self):
        return self.model


# num_classes = 10 
# resnet_model = ResNet50Model(num_classes=num_classes, pretrained=True)
# model_instance = resnet_model.get_model()
# print(model_instance)


# CELL 8
import torch
from torchvision import models
import torch.nn as nn

class DenseNet121Model(nn.Module):
    def __init__(self, num_classes, pretrained=True):
        super(DenseNet121Model, self).__init__()
        
        if pretrained:
            self.model = models.densenet121(weights=models.DenseNet121_Weights.DEFAULT)  
        else:
            self.model = models.densenet121(weights=None)
        for param in self.model.features.parameters():
            param.requires_grad = False
        in_features = self.model.classifier.in_features
        self.model.classifier = nn.Linear(in_features, num_classes)
        for param in self.model.classifier.parameters():
            param.requires_grad = True

    def forward(self, x):
        return self.model(x)
    
    def get_model(self):
        return self.model

# num_classes = 10  
# densenet_model = DenseNet121Model(num_classes=num_classes, pretrained=True)
# model_instance = densenet_model.get_model()
# print(model_instance)

# CELL 10
import torch
import torchvision.models as models
import torch.nn as nn

class VGG16Model(nn.Module):
    def __init__(self, num_classes, pretrained=True):
        super(VGG16Model, self).__init__()
        self.model = models.vgg16(pretrained=pretrained)

        for param in self.model.features.parameters():
            param.requires_grad = False
        in_features = self.model.classifier[6].in_features
        self.model.classifier[6] = nn.Linear(in_features, num_classes)
        for param in self.model.classifier[6].parameters():
            param.requires_grad = True

    def forward(self, x):
        return self.model(x)
        
    def get_model(self):
        return self.model
        
# num_classes = 10  
# vgg_model = VGG16Model(num_classes=num_classes, pretrained=True)
# model_instance = vgg_model.get_model()
# print(model_instance)

# CELL 11
# num_classes = 16

# vgg16_model = VGG16Model(num_classes=num_classes, pretrained=True).get_model()
# print('VGG16 model loaded')
# resnet50_model = ResNet50Model(num_classes=num_classes, pretrained=True).get_model()
# print('ResNet50 model loaded')
# vit_model = ViTModel(num_classes=num_classes, pretrained=True).get_model()
# print('Vision Transformer (ViT) model loaded')
# densenet121_model = DenseNet121Model(num_classes=num_classes, pretrained=True).get_model()
# print('DenseNet121 model loaded')

# CELL 13
import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
from tqdm import tqdm
from torchvision.models import vgg11
from torchvision import models

class VGG11(nn.Module):
    def __init__(self, num_classes=16, pretrained=True):
        super(VGG11, self).__init__()

        self.vgg11 = models.vgg11(pretrained=pretrained)
        for param in self.vgg11.features.parameters():
            param.requires_grad = False
            
        self.vgg11.classifier[6] = nn.Linear(self.vgg11.classifier[6].in_features, num_classes)
    
    def forward(self, x):
        return self.vgg11(x)

    def get_model(self):
        return self.vgg11

# CELL 14
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
vgg11_model = VGG11(num_classes=16, pretrained=True)
vgg11_model = vgg11_model.to(device)
print('VGG11 model loaded')


# CELL 16
from torch.utils.data import DataLoader, random_split

def create_data_loaders(dataset_path, batch_size, val_split=0.2, seed=42):
    torch.manual_seed(seed)

    transform = transforms.Compose([
        transforms.Resize((224, 224)), 
        transforms.ToTensor(),        
        # transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    
    dataset = datasets.ImageFolder(root=dataset_path, transform=transform)
    val_size = int(len(dataset) * val_split)
    train_size = len(dataset) - val_size
    train_dataset, val_dataset = random_split(dataset, [train_size, val_size])
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False, num_workers=2)
    
    print(f"Train size: {train_size}, Validation size: {val_size}")
    print(f"Class names: {dataset.classes}")
    
    return train_loader, val_loader

# CELL 18
import torch
import torch.optim as optim
import torch.nn as nn
import os
import zipfile
from tqdm import tqdm

def fine_tune_model(model_class, dataset_path, output_path, num_classes, epochs=10, batch_size=32, learning_rate=0.001):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
    model = model_class(num_classes=num_classes, pretrained=True)
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()

    # Optimizer configuration for ViT and ResNet
    if isinstance(model, ViTModel):  # For ViT
        optimizer = optim.Adam(model.get_model().heads.head.parameters(), lr=learning_rate)
    elif isinstance(model, ResNet50Model):  # For ResNet
        optimizer = optim.Adam(model.get_model().fc.parameters(), lr=learning_rate)  # Use 'fc' for ResNet
    else:  # For other models (e.g., DenseNet, etc.)
        optimizer = optim.Adam(model.get_model().classifier.parameters(), lr=learning_rate)

    for epoch in range(epochs):
        model.train()
        train_loss = 0.0
        train_correct = 0
        total_samples = 0

        print(f"Epoch {epoch+1}/{epochs}: Training started...")
        for images, labels in tqdm(train_loader, desc="Training", unit="batch"):
            images, labels = images.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            train_loss += loss.item() * images.size(0)
            _, preds = torch.max(outputs, 1)
            train_correct += torch.sum(preds == labels)
            total_samples += images.size(0)

        train_loss_avg = train_loss / total_samples
        train_accuracy = (train_correct.double() / total_samples) * 100
        model.eval()
        val_loss = 0.0
        val_correct = 0
        with torch.no_grad():
            print("Validation started...")
            for images, labels in tqdm(val_loader, desc="Validating", unit="batch"):
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                loss = criterion(outputs, labels)
                val_loss += loss.item() * images.size(0)
                _, preds = torch.max(outputs, 1)
                val_correct += torch.sum(preds == labels)

        val_loss_avg = val_loss / len(val_loader.dataset)
        val_accuracy = (val_correct.double() / len(val_loader.dataset)) * 100
        print(f"Epoch {epoch+1}/{epochs}: "
              f"Training Accuracy: {train_accuracy:.4f}, "
              f"Training Loss: {train_loss_avg:.4f} | "
              f"Validation Accuracy: {val_accuracy:.4f}, "
              f"Validation Loss: {val_loss_avg:.4f}")

    model_name = model_class.__name__.lower()
    model_path = os.path.join(output_path, f"{model_name}_fine_tuned_{num_classes}_classes.pth")
    torch.save(model.state_dict(), model_path)

    # torch.save(model.get_model().state_dict(), model_path)
    print(f"Model saved at {model_path}")
    
    zip_path = model_path.replace(".pth", ".zip")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(model_path, os.path.basename(model_path))
    # os.remove(model_path)
    print(f"Model saved and zipped to {zip_path}")


# CELL 20
dataset_path = "/kaggle/input/labelledimagenet"  
output_path = "/kaggle/working/FinetunedModels" 
os.makedirs(output_path, exist_ok=True)
model_class = VGG11
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=1e-4)

# CELL 21
dataset_path = "/kaggle/input/labelledimagenet"  
output_path = "/kaggle/working/FinetunedModels" 
os.makedirs(output_path, exist_ok=True)
model_class = VGG11
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=2, batch_size=128, learning_rate=1e-4)

# CELL 22
dataset_path = "/kaggle/input/labelledimagenet" 
output_path = "/kaggle/working/FinetunedModels"
os.makedirs(output_path, exist_ok=True)
model_class = ViTModel 
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=1e-4)

# CELL 23
dataset_path = "/kaggle/input/labelledimagenet" 
output_path = "/kaggle/working/FinetunedModels"  
os.makedirs(output_path, exist_ok=True)
model_class = VGG16Model  
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=1e-4)

# CELL 24
dataset_path = "/kaggle/input/labelledimagenet"  
output_path = "/kaggle/working/FinetunedModels" 
os.makedirs(output_path, exist_ok=True)
model_class = DenseNet121Model  
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=1e-4)

# CELL 25
dataset_path = "/kaggle/input/labelledimagenet"  
output_path = "/kaggle/working/FinetunedModels" 
os.makedirs(output_path, exist_ok=True)
model_class = ResNet50Model
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=1e-4)

# CELL 27
dataset_path = "/kaggle/input/cue-conflict"  
output_path = "/kaggle/working/FinetunedModelsCC" 
os.makedirs(output_path, exist_ok=True)
model_class = VGG11
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=0.001)

# CELL 28
dataset_path = "/kaggle/input/cue-conflict"  
output_path = "/kaggle/working/FinetunedModelsDistillation" 
os.makedirs(output_path, exist_ok=True)
model_class = VGG11
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=2, batch_size=128, learning_rate=0.001)

# CELL 29
dataset_path = "/kaggle/input/cue-conflict" 
output_path = "/kaggle/working/FinetunedModelsCC"
os.makedirs(output_path, exist_ok=True)
model_class = ViTModel 
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=0.001)

# CELL 30
dataset_path = "/kaggle/input/cue-conflict" 
output_path = "/kaggle/working/FinetunedModelsCC"  
os.makedirs(output_path, exist_ok=True)
model_class = VGG16Model  
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=0.001)

# CELL 31
dataset_path = "/kaggle/input/cue-conflict"  
output_path = "/kaggle/working/FinetunedModelsCC" 
os.makedirs(output_path, exist_ok=True)
model_class = DenseNet121Model  
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=0.001)

# CELL 32
dataset_path = "/kaggle/input/cue-conflict"  
output_path = "/kaggle/working/FinetunedModelsCC" 
os.makedirs(output_path, exist_ok=True)
model_class = ResNet50Model
fine_tune_model(model_class, dataset_path, output_path, num_classes=16, epochs=10, batch_size=128, learning_rate=0.001)

# CELL 34
import torch
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader
from tqdm import tqdm

def load_fine_tuned_model(model_name, model_path, num_classes=16):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    
    if model_name == "VGG11":
        model = VGG11(num_classes=num_classes, pretrained=False)
    elif model_name == "VGG16":
        model = VGG16Model(num_classes=num_classes, pretrained=False)
    elif model_name == "ResNet50":
        model = ResNet50Model(num_classes=num_classes, pretrained=False)
    elif model_name == "DenseNet121":
        model = DenseNet121Model(num_classes=num_classes, pretrained=False)
    elif model_name == "ViT":
        model = ViTModel(num_classes=num_classes, pretrained=False)
    else:
        raise ValueError(f"Unsupported model name: {model_name}")

    model.load_state_dict(torch.load(model_path, map_location=device))
    model = model.to(device)
    model.eval()
    print(f'{model_name} model loaded and ready for evaluation.')
    return model

def evaluate_model(model, dataset_path, batch_size=32):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    transform = transforms.Compose([
        transforms.Resize((224, 224)), 
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])
    
    eval_dataset = datasets.ImageFolder(root=dataset_path, transform=transform)
    eval_loader = DataLoader(eval_dataset, batch_size=batch_size, shuffle=False, num_workers=2)
    
    print(f"Evaluating on dataset with {len(eval_dataset)} samples and classes: {eval_dataset.classes}")

    total_samples = 0
    correct_predictions = 0
    
    with torch.no_grad():
        for images, labels in tqdm(eval_loader, desc="Evaluating"):
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, preds = torch.max(outputs, 1)
            
            correct_predictions += torch.sum(preds == labels).item()
            total_samples += labels.size(0)
    
    accuracy = (correct_predictions / total_samples) * 100
    print(f"Accuracy on the evaluation dataset: {accuracy:.4f} %")
    
    return accuracy

# CELL 35
import os
import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from tqdm import tqdm
import re

def strip_label_suffix(label):
    return re.sub(r'\d+$', '', label)

def evaluate_cue_conflict_dataset(model, dataset_path, batch_size=32):

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        # transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    eval_dataset = datasets.ImageFolder(root=dataset_path, transform=transform)
    eval_loader = DataLoader(eval_dataset, batch_size=batch_size, shuffle=False, num_workers=2)

    print(f"Evaluating on dataset with {len(eval_dataset)} samples and classes: {eval_dataset.classes}")

    shape_correct = 0
    texture_correct = 0
    total_samples = 0

    cue_correct = 0
    
    with torch.no_grad():
        for images, labels in tqdm(eval_loader, desc="Evaluating"):
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, preds = torch.max(outputs, 1)
    
            for i, pred in enumerate(preds):
                filename = eval_dataset.samples[total_samples + i][0]
                shape_texture = os.path.basename(filename).split("-")
                shape_label = strip_label_suffix(shape_texture[0]) 
                texture_label = strip_label_suffix(shape_texture[1][:-4])  
                pred_class = eval_dataset.classes[pred]
    
                if pred_class == shape_label:
                    shape_correct += 1
                    cue_correct += 1  # Count once for shape match
                elif pred_class == texture_label:  # Use elif to avoid double-counting
                    texture_correct += 1
                    cue_correct += 1
            total_samples += len(preds)
    
    shape_accuracy = shape_correct / total_samples if total_samples > 0 else 0
    texture_accuracy = texture_correct / total_samples if total_samples > 0 else 0
    cue_accuracy = cue_correct / total_samples if total_samples > 0 else 0
    shape_bias = shape_accuracy / cue_accuracy if cue_accuracy > 0 else 0
    texture_bias = 1 - shape_bias


    print("\nFinal Results:")
    print(f"  Shape Accuracy: {shape_accuracy:.4f}")
    print(f"  Texture Accuracy: {texture_accuracy:.4f}")
    print(f"  Cue Accuracy: {cue_accuracy:.4f}")
    print(f"  Shape Bias: {shape_bias:.4f}")
    print(f"  Texture Bias: {texture_bias:.4f}")

    # return {
    #     "Shape Accuracy": shape_accuracy,
    #     "Texture Accuracy": texture_accuracy,
    #     "Cue Accuracy": cue_accuracy,
    #     "Shape Bias": shape_bias,
    #     "Texture Bias": texture_bias
    # }

# CELL 37
model_name = "VGG11"  
model_path = "/kaggle/working/FinetunedModels/vgg11_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 38
model_name = "ViT"  
model_path = "/kaggle/working/FinetunedModels/vitmodel_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 39
model_name = "VGG16"  
model_path = "/kaggle/working/FinetunedModels/vgg16model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 40
model_name = "ResNet50"  
model_path = "/kaggle/working/FinetunedModels/resnet50model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 41
model_name = "DenseNet121"  
model_path = "/kaggle/working/FinetunedModels/densenet121model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 43
model_name = "DenseNet121"  
model_path = "/kaggle/working/FinetunedModelsCC/densenet121model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 44
model_name = "ResNet50"  
model_path = "/kaggle/working/FinetunedModelsCC/resnet50model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 45
model_name = "VGG11"  
model_path = "/kaggle/working/FinetunedModelsCC/vgg11_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 46
model_name = "VGG16"  
model_path = "/kaggle/working/FinetunedModelsCC/vgg16model_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 47
model_name = "ViT"  
model_path = "/kaggle/working/FinetunedModelsCC/vitmodel_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 49
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from tqdm import tqdm
import zipfile
import os

def logit_matching_loss(student_logits, teacher_logits, student_temperature=1.0, teacher_temperature=1.0):
    student_logits = student_logits - student_logits.mean(dim=-1, keepdim=True)
    teacher_logits = teacher_logits - teacher_logits.mean(dim=-1, keepdim=True)
    student_logits = student_logits / student_temperature
    teacher_logits = teacher_logits / teacher_temperature
    loss = F.mse_loss(student_logits, teacher_logits)
    return loss

def distill(model_class, teacher_model, teacher_model_name, train_loader, val_loader, num_classes, 
            epochs=10, batch_size=32, learning_rate=0.001, 
            student_temperature=2.0, teacher_temperature=2.0, alpha=0.5, save_dir="/kaggle/working/DistilledModels"):

    student_model = model_class(num_classes=num_classes)
    optimizer = optim.Adam(student_model.parameters(), lr=learning_rate)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    student_model = student_model.to(device)
    teacher_model = teacher_model.to(device)
    teacher_model.eval()  
    criterion = nn.CrossEntropyLoss()

    for epoch in range(epochs):
        student_model.train()
        running_loss = 0.0

        with tqdm(train_loader, desc=f"Epoch {epoch+1}/{epochs}", unit="batch") as pbar:
            for images, labels in pbar:
                images, labels = images.to(device), labels.to(device)
                student_outputs = student_model(images)
                with torch.no_grad():
                    teacher_outputs = teacher_model(images)
                ce_loss = criterion(student_outputs, labels)
                distillation_loss = logit_matching_loss(student_outputs, teacher_outputs, 
                                                        student_temperature=student_temperature,
                                                        teacher_temperature=teacher_temperature)

                total_loss = (1 - alpha) * ce_loss + alpha * distillation_loss
                optimizer.zero_grad()
                total_loss.backward()
                optimizer.step()
                running_loss += total_loss.item()

                pbar.set_postfix(loss=running_loss / len(pbar))  

        print(f"Epoch {epoch+1}/{epochs}, Loss: {running_loss / len(train_loader)}")
        student_model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = student_model(images)
                _, predicted = torch.max(outputs, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()

        accuracy = 100 * correct / total
        print(f"Validation Accuracy at epoch {epoch+1}: {accuracy:.2f}%")

    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    model_filename = f"{teacher_model_name}_distilled_model.pth" 
    model_path = os.path.join(save_dir, model_filename)
    torch.save(student_model.state_dict(), model_path)
    print(f"Distilled model saved to {model_path}")

    zip_filename = model_filename.replace(".pth", ".zip")
    zip_path = os.path.join(save_dir, zip_filename)
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(model_path, os.path.basename(model_path))
        
    print(f"Distilled model zip file saved to {zip_path}")
    return student_model


# CELL 51
model_name = "VGG11"  
model_path = "/kaggle/working/FinetunedModels/vgg11_fine_tuned_16_classes.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 52

dataset_path = "/kaggle/input/labelledimagenet"
batch_size = 128

train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
teacher_model_name = "VGG16"  
teacher_model_path = "/kaggle/working/FinetunedModels/vgg16model_fine_tuned_16_classes.pth"  
teacher_model = load_fine_tuned_model(teacher_model_name, teacher_model_path, num_classes=16)
student_model_class = VGG11 

distilled_model = distill(
    model_class=student_model_class, 
    teacher_model=teacher_model, 
    teacher_model_name=teacher_model_name,
    train_loader=train_loader,
    val_loader=val_loader,
    num_classes=16,
    epochs=8,
    batch_size=32,
    learning_rate=1e-4,
    student_temperature=1.0,
    teacher_temperature=1.0,
    alpha=0.5
)

# CELL 53
model_name = "VGG11"  
model_path = "/kaggle/working/DistilledModels/distilled_model.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 54
dataset_path = "/kaggle/input/labelledimagenet"
batch_size = 128

train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
teacher_model_name = "ViT" 
teacher_model_path = "/kaggle/working/FinetunedModels/vitmodel_fine_tuned_16_classes.pth" 
teacher_model = load_fine_tuned_model(teacher_model_name, teacher_model_path, num_classes=16)
student_model_class = VGG11 

distilled_model = distill(
    model_class=student_model_class, 
    teacher_model=teacher_model, 
    teacher_model_name=teacher_model_name,
    train_loader=train_loader,
    val_loader=val_loader,
    num_classes=16,
    epochs=8,
    batch_size=32,
    learning_rate=1e-4,
    student_temperature=1.0,
    teacher_temperature=1.0,
    alpha=0.5
)

# CELL 55
model_name = "VGG11"  
model_path = "/kaggle/working/DistilledModels/distilled_model.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 56
dataset_path = "/kaggle/input/labelledimagenet"
batch_size = 128

train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
teacher_model_name = "ViT" 
teacher_model_path = "/kaggle/working/FinetunedModels/vitmodel_fine_tuned_16_classes.pth"  
teacher_model = load_fine_tuned_model(teacher_model_name, teacher_model_path, num_classes=16)

student_model_class = VGG11 
distilled_model = distill(
    model_class=student_model_class, 
    teacher_model=teacher_model, 
    teacher_model_name=teacher_model_name,
    train_loader=train_loader,
    val_loader=val_loader,
    num_classes=16,
    epochs=8,
    batch_size=32,
    learning_rate=0.001,
    student_temperature=1.0,
    teacher_temperature=1.0,
    alpha=0.5
)

# CELL 57
model_name = "VGG11"  
model_path = "/kaggle/working/DistilledModels/distilled_model.pth" 
eval_dataset_path1 = "/kaggle/input/labelledimagenet" 
eval_dataset_path2 = "/kaggle/input/cue-conflict" 
model = load_fine_tuned_model(model_name=model_name, model_path=model_path, num_classes=16)
evaluate_model(model, dataset_path=eval_dataset_path1, batch_size=32)
evaluate_cue_conflict_dataset(model, eval_dataset_path2, batch_size=32)

# CELL 59
import torch
import torch.nn.functional as F
import torch.optim as optim
from tqdm import tqdm  

def logit_matching_loss(student_logits, teacher_logits_list, student_temperature=1.0, teacher_temperature=1.0):
    averaged_teacher_logits = torch.mean(torch.stack(teacher_logits_list), dim=0)
    student_logits = student_logits - student_logits.mean(dim=-1, keepdim=True)
    averaged_teacher_logits = averaged_teacher_logits - averaged_teacher_logits.mean(dim=-1, keepdim=True)
    student_logits = student_logits / student_temperature
    averaged_teacher_logits = averaged_teacher_logits / teacher_temperature
    loss = F.mse_loss(student_logits, averaged_teacher_logits)
    return loss

def multi_teacher_distill(model_class, teacher_models, train_loader, val_loader, num_classes, 
                          epochs=10, batch_size=32, learning_rate=0.001, 
                          student_temperature=2.0, teacher_temperature=2.0, alpha=0.5):
    student_model = model_class(num_classes=num_classes)
    optimizer = optim.Adam(student_model.parameters(), lr=learning_rate)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    student_model.to(device)

    for teacher_model in teacher_models:
        teacher_model.to(device)
        teacher_model.eval()
    criterion = torch.nn.CrossEntropyLoss()
    for epoch in range(epochs):
        student_model.train()
        running_loss = 0.0
        
        epoch_progress = tqdm(train_loader, desc=f"Epoch {epoch+1}/{epochs}", ncols=100, leave=False)

        for images, labels in epoch_progress:
            images, labels = images.to(device), labels.to(device)
            student_outputs = student_model(images)
            
            teacher_logits_list = []
            for teacher_model in teacher_models:
                with torch.no_grad():
                    teacher_logits_list.append(teacher_model(images))
            
            ce_loss = criterion(student_outputs, labels) 
            distillation_loss = logit_matching_loss(student_outputs, teacher_logits_list, 
                                                     student_temperature=student_temperature,
                                                     teacher_temperature=teacher_temperature)
            total_loss = (1 - alpha) * ce_loss + alpha * distillation_loss
            optimizer.zero_grad()
            total_loss.backward()
            optimizer.step()
            running_loss += total_loss.item()
            epoch_progress.set_postfix(loss=running_loss / len(epoch_progress))

        print(f"Epoch {epoch+1}/{epochs}, Training Loss: {running_loss / len(train_loader):.4f}")
        student_model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = student_model(images)
                _, predicted = torch.max(outputs, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
        accuracy = 100 * correct / total
        print(f"Epoch {epoch+1}/{epochs}, Validation Accuracy: {accuracy:.2f}%")
    
    return student_model


# CELL 60
 dataset_path = "/kaggle/input/cue-conflict"
batch_size = 128
train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
teacher_model_1 = VGG16Model(num_classes=16, pretrained=True) 
teacher_model_2 = ViTModel(num_classes=16, pretrained=True) 
student_model_class = VGG11  

multi_teacher_distill(
    model_class=student_model_class, 
    teacher_models=[teacher_model_1, teacher_model_2],  # List of teacher models
    train_loader=train_loader, 
    val_loader=val_loader, 
    num_classes=16, 
    epochs=8, 
    batch_size=32, 
    learning_rate=0.001, 
    student_temperature=1.0, 
    teacher_temperature=1.0, 
    alpha=0.5
)

# CELL 61
dataset_path = "/kaggle/input/cue-conflict"
batch_size = 128
train_loader, val_loader = create_data_loaders(dataset_path, batch_size)
teacher_model_1 = VGG16Model(num_classes=16, pretrained=True) 
teacher_model_2 = ViTModel(num_classes=16, pretrained=True) 
teacher_model_3 = ResNet50Model(num_classes=16, pretrained=True) 

student_model_class = VGG11  

multi_teacher_distill(
    model_class=student_model_class, 
    teacher_models=[teacher_model_1, teacher_model_2, teacher_model_3],  # List of teacher models
    train_loader=train_loader, 
    val_loader=val_loader, 
    num_classes=16, 
    epochs=8, 
    batch_size=32, 
    learning_rate=0.001, 
    student_temperature=1.0, 
    teacher_temperature=1.0, 
    alpha=0.5
)