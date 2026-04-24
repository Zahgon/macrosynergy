
import torch
import torch.nn as nn

from torch.utils.data import Sampler

import numbers

class TimeSeriesSampler(Sampler):
    """
    Batch sampler for datasets indexed by time, to ensure that batches are comprised of 
    samples from contiguous time periods.

    Parameters
    ----------
    dataset : torch.utils.data.Dataset
        The PyTorch dataset to sample from.
    batch_size : int
        Number of samples per batch.
    shuffle : bool, optional
        Whether to shuffle the order of batches. Default is True.
    aggregate_last : bool, optional
        Whether to aggregate the last batch with the previous one if it has length 
        smaller than batch_size. Default is True.
    drop_last : bool, optional
        Whether to drop the last batch if it has length smaller than batch_size.
        Default is False.
    """
    def __init__(self, dataset, batch_size, shuffle = True, aggregate_last = True, drop_last = False):
        # Checks
        self._check_init_params(
            dataset,
            batch_size,
            shuffle,
            aggregate_last,
            drop_last,
        )

        # Attributes
        self.dataset = dataset
        self.batch_size = batch_size
        self.shuffle = shuffle
        self.aggregate_last = aggregate_last
        self.drop_last = drop_last
        
        self.dataset_size = len(dataset)

        # Determine batches
        self.batches = self._create_batches(
            self.batch_size,
            self.dataset_size,
            self.aggregate_last,
            self.drop_last,
        )

    def _create_batches(self, batch_size, dataset_size, aggregate_last, drop_last):
        """ Create list of batches """
        pass

    def __iter__(self):
        """
        Generator for batch indices.
        """
        if self.shuffle:
            batch_indices = torch.randperm(len(self.batches)).tolist()
        else:
            batch_indices = range(len(self.batches))
            
        for idx in batch_indices:
            yield self.batches[idx]

    def __len__(self):
        """ Returns number of batches """
        return len(self.batches)
    
    def _check_init_params(
        self,
        dataset,
        batch_size,
        shuffle,
        aggregate_last,
        drop_last,
    ):
        # dataset
        pass
